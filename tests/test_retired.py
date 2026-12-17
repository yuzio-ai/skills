"""Retain offline regressions without exposing retired skills to installers."""

from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "retired"


def load_tests(loader, tests, pattern):
    # Use a separate discovery root so historical relative imports remain intact.
    tests.addTests(unittest.TestLoader().discover(str(ARCHIVE / "tests")))
    return tests


class RetirementTests(unittest.TestCase):
    def test_template_files_can_be_tracked_without_force(self):
        paths = []
        for skill, folders in [("cadra", ("tasks", "runs")),
                               ("cohestra", ("handoffs", "retrospectives"))]:
            template = ARCHIVE / skill / "assets/project"
            paths.extend([template / ".gitignore.template", template / "README.md"])
            paths.extend(template / folder / ".gitkeep" for folder in folders)
        for path in paths:
            self.assertTrue(path.is_file(), path)
        if (ROOT / ".git").exists():
            result = subprocess.run(
                ["git", "check-ignore", "--no-index", "--", *paths],
                cwd=ROOT, text=True, capture_output=True,
            )
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_retired_skills_are_documented_and_not_discoverable(self):
        retired = {"cadra", "cohestra", "relatra", "vistra"}
        self.assertEqual({p.parent.name for p in ARCHIVE.glob("*/release.json")}, retired)
        self.assertFalse([p for p in ARCHIVE.rglob("*") if p.name.lower() == "skill.md"])
        for name in retired:
            with self.subTest(skill=name):
                self.assertFalse((ROOT / name).exists())
                self.assertTrue((ARCHIVE / "tests" / name / "__init__.py").is_file())
                for guide in ("README.md", "README.zh-CN.md"):
                    text = (ROOT / guide).read_text()
                    self.assertIn(f"(retired/{name}/SKILL.retired.md)", text)
                    self.assertNotIn(f"--skill {name}", text)
                    self.assertNotIn(f"${name}", text)
