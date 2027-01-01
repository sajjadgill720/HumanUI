"""The script-free edition in directory/ must match the skill and stay free of anything Claude's directory refuses."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import directory  # noqa: E402


class Directory(unittest.TestCase):
    def setUp(self):
        self.files = {p.relative_to(directory.OUT).as_posix(): p.read_bytes() for p in directory.OUT.rglob("*") if p.is_file()}

    def test_it_matches_the_skill(self):
        def plain(files):
            return {name: body if name.endswith(".png") else body.replace(b"\r\n", b"\n") for name, body in files.items()}
        self.assertEqual(plain(self.files), plain(directory.contents()), "run python tools/directory.py")

    def test_it_has_no_scripts_and_mentions_none(self):
        for name, body in self.files.items():
            self.assertRegex(name, r"(\.md|\.json|\.png|^LICENSE)$")
            if not name.endswith(".png"):
                self.assertIsNone(re.search(r"\w\.(py|js|sh)\b|scripts/|<skill-folder>|^#!|\bpython3? ", body.decode("utf-8"), re.M), name)

    def test_every_link_leads_somewhere(self):
        for name, body in self.files.items():
            for target in re.findall(r"\]\((?!https?:|#)([^)#]+)", body.decode("utf-8")) if name.endswith(".md") else []:
                self.assertTrue((directory.OUT / name).parent.joinpath(target).is_file(), f"{name}: {target}")

    def test_every_typeface_is_offered(self):
        page = self.files["skills/nolookalike/references/typefaces.md"].decode("utf-8")
        for row in directory.type_pick.pool():
            self.assertRegex(page, rf"(?m)[:,] {re.escape(row['name'])}\*? \(\d")


if __name__ == "__main__":
    unittest.main()
