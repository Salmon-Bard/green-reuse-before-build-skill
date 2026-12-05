#!/usr/bin/env python3
"""Low-overhead multi-forge open-source repository search (GitHub, GitLab, Codeberg).

Uses only Python 3 standard library to minimize dependencies and LLM tool-call loops.
Optional environment variables for higher rate limits:
  GITHUB_TOKEN, GITLAB_TOKEN, CODEBERG_TOKEN
"""

import argparse
import concurrent.futures
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = "green-reuse-before-build-agent-skill/1.0"
TIMEOUT_SEC = 10


def fetch_json(url: str, headers: dict | None = None) -> dict | list:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT_SEC) as resp:
        return json.loads(resp.read().decode("utf-8"))


def search_github(query: str, limit: int, language: str | None, min_stars: int) -> list[dict]:
    q_parts = [query, "archived:false", "fork:false"]
    if language:
        q_parts.append(f"language:{language}")
    if min_stars > 0:
        q_parts.append(f"stars:>={min_stars}")

    params = urllib.parse.urlencode({
        "q": " ".join(q_parts),
        "sort": "stars",
        "order": "desc",
        "per_page": min(limit, 25),
    })
    url = f"https://api.github.com/search/repositories?{params}"
    headers = {"Accept": "application/vnd.github+json"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    data = fetch_json(url, headers)
    results = []
    for item in data.get("items", []):
        lic = (item.get("license") or {}).get("spdx_id") or "MISSING"
        results.append({
            "forge": "github",
            "name": item.get("full_name"),
            "url": item.get("html_url"),
            "description": (item.get("description") or "")[:200],
            "stars": item.get("stargazers_count", 0),
            "forks": item.get("forks_count", 0),
            "language": item.get("language") or "Unknown",
            "license": lic,
            "created_at": (item.get("created_at") or "")[:10],
            "updated_at": (item.get("pushed_at") or item.get("updated_at") or "")[:10],
            "topics": (item.get("topics") or [])[:6],
        })
    return results


def search_gitlab(query: str, limit: int, language: str | None, min_stars: int) -> list[dict]:
    params = urllib.parse.urlencode({
        "search": query,
        "visibility": "public",
        "archived": "false",
        "order_by": "star_count",
        "sort": "desc",
        "per_page": min(limit * 2, 25),
    })
    url = f"https://gitlab.com/api/v4/projects?{params}"
    headers = {}
    token = os.getenv("GITLAB_TOKEN")
    if token:
        headers["PRIVATE-TOKEN"] = token

    data = fetch_json(url, headers)
    results = []
    for item in data:
        if item.get("forked_from_project"):
            continue
        stars = item.get("star_count", 0)
        if stars < min_stars:
            continue
        results.append({
            "forge": "gitlab",
            "name": item.get("path_with_namespace"),
            "url": item.get("web_url"),
            "description": (item.get("description") or "")[:200],
            "stars": stars,
            "forks": item.get("forks_count", 0),
            "language": language or "Check repo",
            "license": "Check repo",
            "created_at": (item.get("created_at") or "")[:10],
            "updated_at": (item.get("last_activity_at") or "")[:10],
            "topics": (item.get("topics") or [])[:6],
        })
        if len(results) >= limit:
            break
    return results


def search_codeberg(query: str, limit: int, language: str | None, min_stars: int) -> list[dict]:
    params = urllib.parse.urlencode({
        "q": query,
        "archived": "false",
        "sort": "stars",
        "order": "desc",
        "limit": min(limit * 2, 25),
    })
    url = f"https://codeberg.org/api/v1/repos/search?{params}"
    headers = {}
    token = os.getenv("CODEBERG_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"

    data = fetch_json(url, headers)
    results = []
    for item in data.get("data", []):
        if item.get("fork"):
            continue
        stars = item.get("stars_count", 0)
        if stars < min_stars:
            continue
        repo_lang = item.get("language") or "Unknown"
        if language and repo_lang.lower() != language.lower():
            continue
        results.append({
            "forge": "codeberg",
            "name": item.get("full_name"),
            "url": item.get("html_url"),
            "description": (item.get("description") or "")[:200],
            "stars": stars,
            "forks": item.get("forks_count", 0),
            "language": repo_lang,
            "license": item.get("license") or "Check repo",
            "created_at": (item.get("created_at") or "")[:10],
            "updated_at": (item.get("updated_at") or "")[:10],
            "topics": [],
        })
        if len(results) >= limit:
            break
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search GitHub, GitLab, and Codeberg for OSS apps.")
    parser.add_argument("query", help="Search keywords (e.g., 'self-hosted invoice billing')")
    parser.add_argument("--limit", type=int, default=10, help="Max results per forge (default: 10)")
    parser.add_argument("--language", default=None, help="Optional primary language filter")
    parser.add_argument("--min-stars-gh", type=int, default=15, help="Min stars on GitHub (default: 15)")
    parser.add_argument("--min-stars-alt", type=int, default=2, help="Min stars on GitLab/Codeberg (default: 2)")
    args = parser.parse_args(argv)

    forges = {
        "github": (search_github, args.min_stars_gh),
        "gitlab": (search_gitlab, args.min_stars_alt),
        "codeberg": (search_codeberg, args.min_stars_alt),
    }

    output = {"query": args.query, "results": [], "errors": []}

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futures = {
            pool.submit(fn, args.query, args.limit, args.language, min_s): name
            for name, (fn, min_s) in forges.items()
        }
        for future in concurrent.futures.as_completed(futures):
            forge_name = futures[future]
            try:
                output["results"].extend(future.result())
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
                output["errors"].append({"forge": forge_name, "error": str(exc)})

    json.dump(output, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
