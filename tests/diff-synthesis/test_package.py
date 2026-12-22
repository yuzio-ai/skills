"""Check standalone distribution and the supported review vocabulary."""

import json
import re
import unittest
from pathlib import Path

from shared.package_checks import SkillPackageChecks, frontmatter


class DiffSynthesisPackagingTests(SkillPackageChecks, unittest.TestCase):
    package = Path(__file__).resolve().parents[2] / "diff-synthesis"

    def test_public_entry(self):
        self.assertRegex(frontmatter(self.package / "SKILL.md"), r"(?m)^license: MIT$")
        for guide in ("README.md", "README.zh-CN.md"):
            with self.subTest(guide=guide):
                text = (self.root / guide).read_text(encoding="utf-8")
                self.assertIn("--skill diff-synthesis", text)
                self.assertIn("$diff-synthesis", text)
                for path in ("SKILL.md", "release.json"):
                    self.assertIn(f"(diff-synthesis/{path})", text)

    def test_protocol_compatibility(self):
        review = self.root / "diff-review"
        self.assertEqual(json.loads((self.package / "release.json").read_text(encoding="utf-8"))["protocol_version"], "1")
        source_protocol = json.loads((review / "release.json").read_text(encoding="utf-8"))["protocol_version"]
        skill = (self.package / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"Diff-Review 协议 (\d+)", skill), [source_protocol])
        states = re.findall(r"^- \*\*(.*?)\*\*", skill, re.M)
        self.assertCountEqual(states, ["已确认", "已排除", "已解决", "待验证"])
        for entry in (skill, (review / "SKILL.md").read_text(encoding="utf-8")):
            self.assertEqual(re.findall(r"^- `(P\d+)`", entry, re.M), ["P0", "P1", "P2", "P3"])
            self.assertEqual(re.findall(r"^\d+\. `([A-Z]+)`", entry, re.M),
                             ["FAIL", "INCONCLUSIVE", "PASS"])
