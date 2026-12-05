# Contributing to `green-reuse-before-build`

Contributions that improve discovery accuracy, add support for additional open-source code forges, strengthen anti-slop heuristics, or reduce token overhead are very welcome.

## Guidelines
1. **Keep it zero-dependency:** `skills/green-reuse-before-build/scripts/search_forges.py` must use only the Python 3 standard library.
2. **Keep `SKILL.md` concise:** Keep the body well under 500 lines and move reference tables or checklists into `references/` to preserve progressive disclosure.
3. **Stay read-only and safe:** Never add scripts that execute untrusted code from remote repositories or clone full Git histories during discovery.
4. **Run tests before opening a PR:**
   ```bash
   python3 -m unittest discover -s tests -v
   ```
