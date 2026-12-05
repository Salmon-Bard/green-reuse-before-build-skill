import io
import json
import pathlib
import sys
import unittest
from unittest.mock import patch

SCRIPT_DIR = pathlib.Path(__file__).resolve().parents[1] / "skills" / "green-reuse-before-build" / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

import search_forges  # noqa: E402


class TestSearchForges(unittest.TestCase):
    def test_github_parses_license_and_missing_license(self):
        fake = {
            "items": [
                {
                    "full_name": "org/invoicer",
                    "html_url": "https://github.com/org/invoicer",
                    "description": "Open source invoicing",
                    "stargazers_count": 420,
                    "forks_count": 35,
                    "language": "TypeScript",
                    "license": {"spdx_id": "MIT"},
                    "created_at": "2023-05-01T00:00:00Z",
                    "pushed_at": "2026-11-10T12:00:00Z",
                    "topics": ["invoicing", "self-hosted"],
                },
                {
                    "full_name": "anon/no-lic",
                    "html_url": "https://github.com/anon/no-lic",
                    "description": None,
                    "stargazers_count": 20,
                    "forks_count": 0,
                    "language": None,
                    "license": None,
                    "created_at": "2026-11-01T00:00:00Z",
                    "updated_at": "2026-11-02T00:00:00Z",
                    "topics": [],
                },
            ]
        }
        with patch.object(search_forges, "fetch_json", return_value=fake):
            res = search_forges.search_github("invoice", 10, None, 15)

        self.assertEqual(len(res), 2)
        self.assertEqual(res[0]["license"], "MIT")
        self.assertEqual(res[0]["updated_at"], "2026-11-10")
        self.assertEqual(res[1]["license"], "MISSING")
        self.assertEqual(res[1]["language"], "Unknown")

    def test_gitlab_filters_forks_and_low_stars(self):
        fake = [
            {
                "path_with_namespace": "g/forked",
                "web_url": "https://gitlab.com/g/forked",
                "star_count": 50,
                "forked_from_project": {"id": 1},
            },
            {
                "path_with_namespace": "g/tiny",
                "web_url": "https://gitlab.com/g/tiny",
                "star_count": 1,
            },
            {
                "path_with_namespace": "g/good",
                "web_url": "https://gitlab.com/g/good",
                "star_count": 12,
                "forks_count": 3,
                "description": "Great app",
                "created_at": "2024-01-01T00:00:00Z",
                "last_activity_at": "2026-10-01T00:00:00Z",
                "topics": ["crm"],
            },
        ]
        with patch.object(search_forges, "fetch_json", return_value=fake):
            res = search_forges.search_gitlab("crm", 10, None, 2)

        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["name"], "g/good")

    def test_codeberg_filters_forks_and_language(self):
        fake = {
            "data": [
                {
                    "full_name": "u/forked",
                    "html_url": "https://codeberg.org/u/forked",
                    "stars_count": 30,
                    "fork": True,
                    "language": "Go",
                },
                {
                    "full_name": "u/rustapp",
                    "html_url": "https://codeberg.org/u/rustapp",
                    "stars_count": 18,
                    "fork": False,
                    "language": "Rust",
                },
                {
                    "full_name": "u/goapp",
                    "html_url": "https://codeberg.org/u/goapp",
                    "stars_count": 14,
                    "fork": False,
                    "language": "Go",
                    "forks_count": 2,
                    "created_at": "2024-02-02T00:00:00Z",
                    "updated_at": "2026-09-09T00:00:00Z",
                },
            ]
        }
        with patch.object(search_forges, "fetch_json", return_value=fake):
            res = search_forges.search_codeberg("tracker", 10, "go", 2)

        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["name"], "u/goapp")

    def test_main_handles_partial_forge_failure(self):
        def side_effect(url, headers=None):
            if "github.com" in url:
                raise TimeoutError("rate limit timeout")
            if "gitlab.com" in url:
                return [
                    {
                        "path_with_namespace": "team/app",
                        "web_url": "https://gitlab.com/team/app",
                        "star_count": 10,
                    }
                ]
            return {"data": []}

        buf = io.StringIO()
        with patch.object(search_forges, "fetch_json", side_effect=side_effect), patch.object(
            sys, "stdout", buf
        ):
            code = search_forges.main(["kanban"])

        self.assertEqual(code, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(len(parsed["results"]), 1)
        self.assertEqual(len(parsed["errors"]), 1)
        self.assertEqual(parsed["errors"][0]["forge"], "github")


if __name__ == "__main__":
    unittest.main()
