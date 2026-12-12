import tempfile
import unittest
from pathlib import Path

from scripts.validate_skills import validate_skill_dir, validate_skills_root


class ValidateSkillsTest(unittest.TestCase):
    def validate_header(self, header):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "review"
            d.mkdir()
            (d / "SKILL.md").write_text(f"---\n{header}\n---\n# Review\n", encoding="utf-8")
            return validate_skill_dir(d)

    def test_duplicate_fields_point_to_both_lines(self):
        errors = self.validate_header(
            "name: other\n# A copied header follows\nname: review\ndescription: Check a patch before release."
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("duplicate", errors[0])
        self.assertIn("name", errors[0])
        self.assertIn("line 4", errors[0])
        self.assertIn("line 2", errors[0])

    def test_nested_fields_cannot_supply_required_metadata(self):
        errors = self.validate_header(
            "name: review\nmetadata:\n  description: This describes an optional field."
        )
        self.assertTrue(any("description" in e for e in errors))

    def test_nested_name_does_not_replace_the_skill_name(self):
        errors = self.validate_header(
            'name: review\ndescription: "Review: check a patch before release."\nmetadata:\n  name: plugin'
        )
        self.assertEqual(errors, [])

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
