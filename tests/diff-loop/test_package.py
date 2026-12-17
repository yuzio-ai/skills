"""Verify the independently distributed Diff-Loop package."""

import json
import re
import unittest
from pathlib import Path

from shared.package_checks import SkillPackageChecks, frontmatter, resource_graph


class DiffLoopPackagingTests(SkillPackageChecks, unittest.TestCase):
    package = Path(__file__).resolve().parents[2] / "diff-loop"
    extra_resources = ("agents/openai.yaml",)

    def test_reviewers_can_reach_the_shared_standard_from_the_entry(self):
        standard = self.package / "references/review.md"
        self.assertIn(standard, resource_graph(self.package))
        self.assertTrue(standard.read_text(encoding="utf-8").strip())

    def test_protocol_and_skill_contract(self):
        release = json.loads((self.package / "release.json").read_text(encoding="utf-8"))
        self.assertEqual(release["protocol_version"], "1")
        self.assertRegex(frontmatter(self.package / "SKILL.md"), r"(?m)^license:\s*MIT$")
        skill_text = (self.package / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("[release.json](release.json)", skill_text)
        self.assertIn("[统一审查标准](references/review.md)", skill_text)
        self.assertIn("`Unverified` 补证后由审查者转为 `Open` 或 `Dismissed`", skill_text)

        review_text = (self.package / "references/review.md").read_text(encoding="utf-8")
        self.assertIn("仅 `Resolved` 与 `Dismissed` 可关闭", review_text)
        # Diagnoses explain findings without adding protocol states or verdicts.
        statuses = re.findall(r"^\|[ \t]*`([^`\r\n]+)`[ \t]*\|", review_text, re.MULTILINE)
        self.assertCountEqual(
            statuses, ["New", "Open", "Fixed", "Resolved", "Dismissed", "Unverified"]
        )
        verdicts = re.findall(r"^\d+\.[ \t]+`([^`\r\n]+)`", review_text, re.MULTILINE)
        self.assertEqual(verdicts, ["FAIL", "INCONCLUSIVE", "PASS"])

    def test_openai_agent_metadata(self):
        metadata = (self.package / "agents/openai.yaml").read_text(encoding="utf-8")
        interface = re.search(r"(?m)^interface:[ \t]*\n((?:[ \t]+.+\n?)+)", metadata)
        self.assertIsNotNone(interface)
        fields = dict(re.findall(r'(?m)^[ \t]+(\w+):[ \t]*"(.+)"[ \t]*$', interface[1]))
        self.assertEqual(fields["display_name"], "Diff-Loop")
        self.assertTrue(fields["short_description"].strip())
        self.assertRegex(fields["default_prompt"], r"\$diff-loop(?![a-zA-Z0-9_-])")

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
