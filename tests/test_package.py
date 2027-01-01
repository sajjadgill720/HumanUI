"""Checks that the skill and plugin files are valid, linked and lightweight."""
import json
import re
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "nolookalike"
sys.path.insert(0, str(ROOT / "tools"))

import package  # noqa: E402


def read(path):
    return path.read_text(encoding="utf-8")


class Package(unittest.TestCase):
    def setUp(self):
        self.skill = read(SKILL / "SKILL.md")
        self.fields = dict(re.findall(r"^([a-z-]+): (.+)$", self.skill.split("---")[1], re.M))

    def test_frontmatter(self):
        self.assertEqual(self.fields["name"], SKILL.name)
        self.assertLessEqual(len(self.fields["description"]), 1024)
        self.assertNotRegex(self.fields["description"], r": |[<>]")

    def test_skill_stays_light(self):
        """Guidance nobody opens can't help. To add something, take something weaker out."""
        self.assertLessEqual(len(self.skill.split()), 1300)
        self.assertLessEqual(len(self.skill.split()) + sum(len(read(r).split()) for r in (SKILL / "references").glob("*.md")), 4100)

    def test_every_reference_is_linked_from_the_skill(self):
        for reference in (SKILL / "references").glob("*.md"):
            self.assertIn(f"references/{reference.name}", self.skill)

    def test_local_links_resolve(self):
        for page in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", read(page)):
                if not re.match(r"[a-z]+:", target):
                    self.assertTrue((page.parent / target).exists(), f"{page.relative_to(ROOT)} -> {target}")

    def test_versions_and_names_agree(self):
        plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
        market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        self.assertIn(f"## {plugin['version']}", read(ROOT / "CHANGELOG.md"))

    def test_marketplace_entry_tells_people_what_they_are_adding(self):
        """Before someone adds the plugin, an app may show only what its marketplace entry says."""
        plugin = json.loads(read(ROOT / ".claude-plugin" / "plugin.json"))
        entry = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))["plugins"][0]
        for field in ("description", "author", "homepage", "repository", "license", "keywords"):
            self.assertEqual(entry.get(field), plugin[field], field)

    def test_icon_suits_the_directory(self):
        """Claude's directory takes a square PNG of 512 to 2048px, under 2 MB."""
        icon = (ROOT / ".claude-plugin" / "icon.png").read_bytes()
        width, height = (int.from_bytes(icon[at:at + 4], "big") for at in (16, 20))
        self.assertEqual(icon[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(width, height)
        self.assertTrue(512 <= width <= 2048 and len(icon) < 2_000_000)

    def test_download_matches_the_skill(self):
        with zipfile.ZipFile(package.PACKAGE) as built:
            files = {name: built.read(name) for name in built.namelist()}
        self.assertTrue(files == package.contents(), "nolookalike.skill is out of date: run python tools/package.py")

    def test_skill_prescribes_no_palette(self):
        """A recommended colour becomes the next default, so skill text holds no hex values."""
        for page in SKILL.rglob("*.md"):
            if "evals" not in page.parts:
                self.assertNotRegex(read(page), r"#[0-9a-fA-F]{6}\b", page.name)


if __name__ == "__main__":
    unittest.main()
