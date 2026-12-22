"""Verify the independently distributed Diff-Review package."""

import json
import re
import unittest
from pathlib import Path

from shared.package_checks import SkillPackageChecks, frontmatter


class DiffReviewPackagingTests(SkillPackageChecks, unittest.TestCase):
    package = Path(__file__).resolve().parents[2] / "diff-review"

    def test_only_current_review_entry_is_published(self):
        self.assertFalse((self.root / "diff-loop/SKILL.md").exists())
        self.assertRegex(frontmatter(self.package / "SKILL.md"), r"(?m)^license:\s*MIT$")
        for guide in ("README.md", "README.zh-CN.md"):
            with self.subTest(guide=guide):
                text = (self.root / guide).read_text(encoding="utf-8")
                self.assertIn("--skill diff-review", text)
                self.assertIn("$diff-review", text)
                self.assertNotRegex(text, r"(?:--skill\s+|\$)diff-loop\b")

    def test_report_protocol(self):
        release = json.loads((self.package / "release.json").read_text(encoding="utf-8"))
        self.assertEqual(release["protocol_version"], "4")
        skill = (self.package / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("[release.json](release.json)", skill)
        priorities = re.findall(r"^- `(P\d+)`", skill, re.MULTILINE)
        self.assertEqual(priorities, ["P0", "P1", "P2", "P3"])
        verdicts = re.findall(r"^\d+\. `([A-Z]+)`", skill, re.MULTILINE)
        self.assertEqual(verdicts, ["FAIL", "INCONCLUSIVE", "PASS"])
        self.assertNotRegex(skill, r"(?i)SHA-?256|NUL 字节")
        self.assertNotRegex(skill, r"`(?:New|Open|Fixed|Resolved|Dismissed|Unverified)`")

    def test_package_text_hygiene(self):
        for path in self.package.rglob("*"):
            if not path.is_file():
                continue
            with self.subTest(path=path.relative_to(self.package)):
                text = path.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"/(?:Users|home)/[^\s/]+/")
                self.assertTrue(text.endswith("\n"))
                self.assertTrue(all(line == line.rstrip() for line in text.splitlines()))


if __name__ == "__main__":
    unittest.main()
