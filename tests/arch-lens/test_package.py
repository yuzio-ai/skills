"""Check that Arch-Lens can be copied and used independently."""

import json
import re
import unittest
from pathlib import Path

from shared.package_checks import SkillPackageChecks, frontmatter


class ArchLensPackagingTests(SkillPackageChecks, unittest.TestCase):
    package = Path(__file__).resolve().parents[2] / "arch-lens"
    extra_resources = ("agents/openai.yaml",)

    def test_architecture_protocol(self):
        release = json.loads((self.package / "release.json").read_text(encoding="utf-8"))
        self.assertEqual(release["protocol_version"], "1")
        header = frontmatter(self.package / "SKILL.md")
        self.assertRegex(header, r"(?m)^license:\s*MIT$")
        self.assertRegex(header, r"(?m)^description:.*仅讨论规则不触发执行")
        skill = (self.package / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("[release.json](release.json)", skill)
        for conclusion in ("**已确认冗余**", "**设计改进机会**", "**待验证疑点**", "**建议保留**"):
            self.assertIn(conclusion, skill)

    def test_host_invocation(self):
        metadata = (self.package / "agents/openai.yaml").read_text(encoding="utf-8")
        # The package uses a flat interface mapping with quoted string values.
        interface = re.search(r"(?m)^interface:[ \t]*\n((?:[ \t]+.+\n?)+)", metadata)
        self.assertIsNotNone(interface)
        fields = dict(re.findall(r'(?m)^[ \t]+(\w+):[ \t]*"(.+)"[ \t]*$', interface[1]))
        self.assertEqual(fields["display_name"], "Arch-Lens")
        self.assertTrue(fields["short_description"].strip())
        self.assertRegex(fields["default_prompt"], r"\$arch-lens(?![a-zA-Z0-9_-])")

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
