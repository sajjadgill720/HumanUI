"""Rebuild nolookalike.skill, the file people upload to the Claude apps.

Run it after changing anything in skills/nolookalike. The evaluation cases are left
out because using the skill doesn't need them.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "nolookalike"
PACKAGE = ROOT / "nolookalike.skill"


def contents():
    """Map each path in the package to its bytes, with the same line endings everywhere."""
    return {
        path.relative_to(SKILL.parent).as_posix(): path.read_bytes().replace(b"\r\n", b"\n")
        for path in sorted(SKILL.rglob("*"))
        if path.is_file() and not {"evals", "__pycache__"} & set(path.parts) and not path.name.startswith(".")
    }


if __name__ == "__main__":
    with zipfile.ZipFile(PACKAGE, "w") as package:
        for name, data in contents().items():
            # A fixed date means an unchanged skill gives an unchanged file.
            entry = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            package.writestr(entry, data)
    print(f"Wrote {PACKAGE.name}")
