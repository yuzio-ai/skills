"""Validate the standalone Exp-Dive package and its host entry."""

import json
import re
import unittest
from pathlib import Path

from shared.package_checks import SkillPackageChecks, frontmatter


class ExpDivePackagingTests(SkillPackageChecks, unittest.TestCase):
    package = Path(__file__).resolve().parents[2] / "exp-dive"
    extra_resources = ("agents/openai.yaml",)

    def test_minimal_package(self):
        files = {p.relative_to(self.package).as_posix()
                 for p in self.package.rglob("*") if p.is_file()}
        self.assertEqual(files, {"SKILL.md", "LICENSE", "release.json", "agents/openai.yaml"})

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

    def test_host_invocation(self):
        metadata = (self.package / "agents/openai.yaml").read_text(encoding="utf-8")
        # Accept only the generator's flat interface. Omitting policy keeps implicit invocation enabled.
        header, *lines = metadata.splitlines()
        self.assertEqual(header, "interface:")
        fields = {}
        for line in lines:
            match = re.fullmatch(r'  (\w+): (".*")', line)
            self.assertIsNotNone(match, line)
            key, value = match.groups()
            self.assertNotIn(key, fields)
            fields[key] = json.loads(value)
        self.assertEqual(set(fields), {"display_name", "short_description", "default_prompt"})
        self.assertEqual(fields["display_name"], "Exp-Dive")
        self.assertTrue(25 <= len(fields["short_description"].strip()) <= 64)
        self.assertRegex(fields["default_prompt"], r"\$exp-dive(?![a-zA-Z0-9_-])")
