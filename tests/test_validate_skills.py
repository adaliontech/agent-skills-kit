import tempfile
import unittest
from pathlib import Path

from scripts.validate_skills import validate_skill_dir, validate_skills_root


class ValidateSkillsTest(unittest.TestCase):
    def test_bundled_skills_pass(self):
        repo_root = Path(__file__).resolve().parent.parent
        count, errors = validate_skills_root(repo_root / "skills")
        self.assertGreaterEqual(count, 4)
        self.assertEqual(errors, [])

    def test_rejects_missing_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "broken-skill"
            d.mkdir()
            (d / "SKILL.md").write_text("# No Frontmatter\nHello.\n", encoding="utf-8")
            errors = validate_skill_dir(d)
            self.assertTrue(any("Missing YAML frontmatter" in e for e in errors))

    def test_rejects_mismatched_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "folder-name"
            d.mkdir()
            (d / "SKILL.md").write_text(
                "---\nname: other-name\ndescription: A sufficiently descriptive test skill.\n---\n# Title\n",
                encoding="utf-8",
            )
            errors = validate_skill_dir(d)
            self.assertTrue(any("!= directory name" in e for e in errors))

    def test_rejects_hardcoded_home_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "leaky-skill"
            d.mkdir()
            (d / "SKILL.md").write_text(
                "---\nname: leaky-skill\ndescription: A sufficiently descriptive test skill.\n---\n"
                "# Leaky\nRead /Users/alice/secrets.txt\n",
                encoding="utf-8",
            )
            errors = validate_skill_dir(d)
            self.assertTrue(any("hardcoded local home path" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
