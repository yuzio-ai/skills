"""Validate the standalone Exp-Dive package."""

import json
import re
import unittest
from pathlib import Path

from shared.package_checks import SkillPackageChecks, frontmatter


class ExpDivePackagingTests(SkillPackageChecks, unittest.TestCase):
    package = Path(__file__).resolve().parents[2] / "exp-dive"

    def test_minimal_package(self):
        files = {p.relative_to(self.package).as_posix()
                 for p in self.package.rglob("*") if p.is_file()}
        self.assertEqual(files, {"SKILL.md", "LICENSE", "release.json"})

    def test_discussion_protocol(self):
        release = json.loads((self.package / "release.json").read_text(encoding="utf-8"))
        self.assertEqual(release["protocol_version"], "1")
        self.assertRegex(frontmatter(self.package / "SKILL.md"), r"(?m)^license: MIT$")
        body = (self.package / "SKILL.md").read_text(encoding="utf-8").partition("\n---\n")[2]
        self.assertIn("[release.json](release.json)", body)
        # Check complete permission statements so a negation cannot change scope unnoticed.
        statements = re.split(r"[。\n]", body)
        self.assertIn("明确要求保存时只写指定资料（如 `TASK.md`），保留已有无关内容", statements)
        self.assertIn("认可结论或要求保存都不授予实施权限", statements)

