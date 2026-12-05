# Security Policy

Because Agent Skills operate inside AI coding harnesses with access to local terminals and tools, transparency and minimal privilege are first-class priorities for this repository.

## What This Skill Does (and Does Not Do)
- **Network Access:** `skills/green-reuse-before-build/scripts/search_forges.py` performs read-only HTTP `GET` requests exclusively to public repository search APIs (`api.github.com`, `gitlab.com`, `codeberg.org`).
- **Credentials:** Reads optional environment variables (`GITHUB_TOKEN`, `GITLAB_TOKEN`, `CODEBERG_TOKEN`) solely to attach standard auth headers to their respective hosts. Never logs, stores, or transmits credentials elsewhere.
- **Filesystem:** Does not write files, modify system configs, or run `git clone` during discovery.
- **No External Packages:** Zero third-party `pip` or `npm` runtime dependencies.

## Reporting a Vulnerability
If you discover a prompt-injection risk, script bug, or security concern, please open a private security advisory on GitHub or email the maintainer directly rather than disclosing it publicly before a fix is available.
