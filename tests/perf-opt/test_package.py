"""Check that Perf-Opt can be copied and used independently."""

import json
import re
import unittest
from pathlib import Path

from shared.package_checks import SkillPackageChecks, frontmatter


class PerfOptPackagingTests(SkillPackageChecks, unittest.TestCase):
    package = Path(__file__).resolve().parents[2] / "perf-opt"
    extra_resources = ("agents/openai.yaml",)

    def test_protocol_and_skill_contract(self):
        release = json.loads((self.package / "release.json").read_text(encoding="utf-8"))
        self.assertRegex(release["protocol_version"], r"^[1-9]\d*$")
        skill_text = (self.package / "SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(frontmatter(self.package / "SKILL.md"), r"(?m)^license:\s*MIT$")
        self.assertIn("[release.json](release.json)", skill_text)
        for label in ("**假设**", "**实测**", "**已验证收益**"):
            self.assertIn(label, skill_text)

    def test_openai_agent_metadata(self):
        yaml_text = (self.package / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertRegex(yaml_text, r"(?m)^interface:\s*$")
        for key in ("display_name", "short_description", "default_prompt"):
            match = re.search(rf'(?m)^\s+{key}:\s*(.+?)\s*$', yaml_text)
            self.assertIsNotNone(match, f"Missing {key}")
            value = match[1].strip().strip("\"'")
            self.assertTrue(value, f"Empty {key}")
        self.assertIn("$perf-opt", yaml_text)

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
