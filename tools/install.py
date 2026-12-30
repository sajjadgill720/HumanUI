"""Copy the skill into ~/.claude/skills, so the copy you use is the copy you tested.

If the installed copy has changes that aren't here, it stops and lists them. --force replaces it anyway.
"""
import shutil
import sys
from pathlib import Path

from package import SKILL

TARGET = Path.home() / ".claude" / "skills" / SKILL.name
STAMP = ".installed-from-repo"


def files(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes().replace(b"\r\n", b"\n")
            for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.name != STAMP and "results" not in p.parts}


def edited_since_install(target):
    """Files changed in the installed copy after it was last written, judged by the stamp's date."""
    stamp = target / STAMP
    since = stamp.stat().st_mtime if stamp.exists() else 0
    return sorted(name for name in files(target) if (target / name).stat().st_mtime > since)


def main(force=False, target=TARGET):
    ours = files(SKILL)
    if target.exists() and not force:
        theirs = files(target)
        lost = [n for n in edited_since_install(target) if theirs[n] != ours.get(n)]
        if lost:
            print("The installed copy has changes that aren't in this repository:\n  " + "\n  ".join(lost)
                  + "\nBring them here first, or use --force to replace them.")
            return 1
    if target.exists():
        shutil.rmtree(target)
    for name, data in ours.items():
        (target / name).parent.mkdir(parents=True, exist_ok=True)
        (target / name).write_bytes(data)
    (target / STAMP).write_text("Edit the repository, then run tools/install.py. Changes made here are easy to lose.\n", encoding="utf-8")
    print(f"Installed {len(ours)} files in {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main("--force" in sys.argv))
