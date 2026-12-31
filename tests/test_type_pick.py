"""The picker must give different projects different faces, and only faces that can be loaded."""
import contextlib
import io
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "nolookalike" / "scripts"))
import type_pick  # noqa: E402


def run(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = type_pick.main(list(args))
    return code, out.getvalue()


class Pool(unittest.TestCase):
    def test_every_voice_is_well_stocked_and_no_face_repeats(self):
        rows = type_pick.pool()
        self.assertEqual({r["voice"] for r in rows}, set(type_pick.VOICES))
        self.assertGreaterEqual(min(Counter(r["voice"] for r in rows).values()), 8)
        self.assertEqual(max(Counter(r["name"] for r in rows).values()), 1)

    def test_reading_faces_have_a_real_bold(self):
        for row in type_pick.pool():
            if row.get("reading"):
                self.assertGreaterEqual(type_pick.heaviest(row), 600, row["name"])

    def test_the_plain_voice_can_carry_a_whole_page(self):
        for row in type_pick.pool():
            if row["voice"] == "guide":
                self.assertTrue(row.get("reading") and row["kind"] == "Sans Serif", row["name"])


class Deal(unittest.TestCase):
    def names(self, *args, **kwargs):
        return [head["name"] for head, _ in type_pick.deal(*args, **kwargs)]

    def test_same_project_same_deal(self):
        self.assertEqual(self.names("Rooftop Honey", ["host"]), self.names(" rooftop honey ", ["host"]))

    def test_projects_spread_across_the_voice(self):
        for voice in type_pick.VOICES:
            first = Counter(self.names(f"project {i}", [voice])[0] for i in range(300))
            stock = sum(r["voice"] == voice for r in type_pick.pool())
            self.assertEqual(len(first), stock, voice)
            self.assertLess(max(first.values()), 300 * 2.2 / stock, voice)

    def test_voices_take_turns_and_nothing_repeats(self):
        pairs = type_pick.deal("Kal", ["note", "press"], count=4)
        self.assertEqual([h["voice"] for h, _ in pairs], ["note", "press", "note", "press"])
        self.assertTrue(all(body and body.get("reading") for _, body in pairs))

    def test_script_and_avoid_are_respected(self):
        for head, body in type_pick.deal("Kal", ["scribe", "witness"], script="arabic"):
            self.assertIn("arabic", head["scripts"])
            self.assertIn("arabic", body["scripts"])
        first = self.names("Kal", ["host"])[0]
        self.assertNotIn(first, self.names("Kal", ["host"], avoid={first}))


class Instructions(unittest.TestCase):
    def test_no_example_names_a_voice(self):
        """Claude copies the example: 'host' and 'maker' in the command once put both landing pages in slabs."""
        skill = Path(type_pick.__file__).resolve().parent.parent
        for page in [skill / "SKILL.md", *(skill / "references").glob("*.md"), Path(type_pick.__file__)]:
            for line in page.read_text(encoding="utf-8").splitlines():
                if "type_pick.py" in line:
                    self.assertNotRegex(line, r"--voice (?:" + "|".join(type_pick.VOICES) + r")\b", page.name)


class CommandLine(unittest.TestCase):
    def test_skips_faces_the_project_already_uses(self):
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder) / "a.html"
            page.write_text('<link href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@400">', encoding="utf-8")
            self.assertEqual(type_pick.in_use(folder, type_pick.pool()), {"Alegreya Sans"})
            code, out = run("Kal", "--voice", "neighbour", "--used-in", folder, "--specimen", str(Path(folder) / "s.html"))
            self.assertEqual(code, 0)
            self.assertIn("already in use here: Alegreya Sans", out)
            self.assertIn("fonts.googleapis.com", (Path(folder) / "s.html").read_text(encoding="utf-8"))

    def test_bad_input(self):
        self.assertEqual(run("Kal")[0], 2)
        self.assertEqual(run("Kal", "--voice", "host", "--used-in", "no-such-folder")[0], 2)
        self.assertEqual(run("Kal", "--voice", "note", "--script", "arabic")[0], 1)
        self.assertEqual(run("--voices")[0], 0)

    def test_idea_changes_the_deal_and_is_repeatable(self):
        deals = {run("Kal", "--voice", "guide", *idea)[1] for idea in ([], ["--idea", "tomorrow and yesterday share a word"], ["--idea", "one word a day"])}
        self.assertEqual(len(deals), 3)
        again = [run("Kal", "--voice", "guide", "--idea", "one word a day")[1] for _ in range(2)]
        self.assertEqual(again[0], again[1])


if __name__ == "__main__":
    unittest.main()
