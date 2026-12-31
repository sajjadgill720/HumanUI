"""The installer must never throw away edits made in the installed copy."""
import contextlib
import io
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import install  # noqa: E402


class Install(unittest.TestCase):
    def test_edits_in_the_installed_copy_are_protected(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
            target = Path(folder) / "nolookalike"
            self.assertEqual(install.main(target=target), 0)
            self.assertEqual(install.files(target), install.files(install.SKILL))
            self.assertEqual(install.main(target=target), 0)
            skill = target / "SKILL.md"
            skill.write_text("my edit", encoding="utf-8")
            later = time.time() + 5
            os.utime(skill, (later, later))
            self.assertEqual(install.main(target=target), 1)
            self.assertEqual(skill.read_text(encoding="utf-8"), "my edit")
            self.assertEqual(install.main(force=True, target=target), 0)


if __name__ == "__main__":
    unittest.main()
