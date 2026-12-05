import json
import pathlib
import re
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "skills" / "green-reuse-before-build"
SKILL_MD = SKILL_DIR / "SKILL.md"


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, flags=re.DOTALL)
    if not match:
        raise AssertionError("SKILL.md must begin with valid YAML frontmatter delimited by ---")
    raw_fm, body = match.group(1), match.group(2)
    fields: dict[str, str] = {}
    for line in raw_fm.splitlines():
        if not line.strip() or line.startswith("  "):
            continue
        key, _, val = line.partition(":")
        fields[key.strip()] = val.strip().strip('"').strip("'")
    return fields, body


class TestSkillSpecification(unittest.TestCase):
    def test_skill_frontmatter_and_body_limits(self):
        self.assertTrue(SKILL_MD.is_file(), "SKILL.md is missing")
        content = SKILL_MD.read_text(encoding="utf-8")
        fields, body = parse_frontmatter(content)

        name = fields.get("name", "")
        desc = fields.get("description", "")

        self.assertEqual(name, SKILL_DIR.name, "Frontmatter name must match skill directory name")
        self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertLessEqual(len(name), 64)

        self.assertTrue(desc, "description is required")
        self.assertLessEqual(len(desc), 1024, "description must be <= 1024 characters")

        body_lines = body.strip().splitlines()
        self.assertLessEqual(len(body_lines), 500, "SKILL.md body should stay under 500 lines")

    def test_referenced_files_exist(self):
        self.assertTrue((SKILL_DIR / "references" / "evaluation-rubric.md").is_file())
        self.assertTrue((SKILL_DIR / "scripts" / "search_forges.py").is_file())

    def test_claude_plugin_manifests_valid(self):
        plugin_path = REPO_ROOT / ".claude-plugin" / "plugin.json"
        marketplace_path = REPO_ROOT / ".claude-plugin" / "marketplace.json"

        plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "green-reuse-before-build")
        self.assertTrue(plugin.get("version"))

        marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
        self.assertTrue(marketplace.get("name"))
        self.assertTrue(marketplace.get("owner", {}).get("name"))
        self.assertGreaterEqual(len(marketplace.get("plugins", [])), 1)
        for entry in marketplace["plugins"]:
            self.assertTrue(entry["source"].startswith("./"), "Plugin source must be a relative ./ path")


if __name__ == "__main__":
    unittest.main()
