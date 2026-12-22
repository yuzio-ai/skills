"""Check that Arch-Lens can be copied and used independently."""

import json
import unittest
from pathlib import Path

from shared.package_checks import SkillPackageChecks, frontmatter


class ArchLensPackagingTests(SkillPackageChecks, unittest.TestCase):
    package = Path(__file__).resolve().parents[2] / "arch-lens"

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
