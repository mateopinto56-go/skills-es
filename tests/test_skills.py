import re, subprocess, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
FRONT = re.compile(r"\A---\nname: (.+)\ndescription: (.+)\n---\n", re.S)

class Skills(unittest.TestCase):
    def test_there_are_skills(self):
        self.assertGreaterEqual(len(SKILLS), 5)

    def test_frontmatter_and_name_matches_folder(self):
        for f in SKILLS:
            m = FRONT.match(f.read_text())
            self.assertIsNotNone(m, f"bad frontmatter: {f}")
            self.assertEqual(m.group(1).strip(), f.parent.name)
            self.assertGreater(len(m.group(2)), 40)

    def test_readmes_list_every_skill(self):
        expected = {f.parent.name for f in SKILLS}
        listed = {}
        for readme in ("README.md", "README.es.md"):
            text = (ROOT / readme).read_text(encoding="utf-8")
            names = set(re.findall(r"^\|\s*`([^`]+)`\s*\|", text, re.M))
            self.assertEqual(
                names,
                expected,
                f"{readme} mismatch: missing={sorted(expected - names)}, extra={sorted(names - expected)}",
            )
            listed[readme] = names
        self.assertEqual(listed["README.md"], listed["README.es.md"])

    def test_no_personal_paths(self):
        for f in ROOT.rglob("*.md"):
            self.assertNotRegex(f.read_text(), r"/Us[e]rs/|/Vol[u]mes/", str(f))

class InstallScript(unittest.TestCase):
    def run_script(self, *args):
        return subprocess.run(
            ["bash", "install.sh", *args], cwd=ROOT, capture_output=True, text=True
        )

    def test_help_exits_zero(self):
        for flag in ("-h", "--help"):
            r = self.run_script(flag)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("usage: bash install.sh <destination-folder>", r.stdout)

    def test_rejects_unknown_option(self):
        r = self.run_script("--bogus")
        self.assertEqual(r.returncode, 2)
        self.assertIn("usage: bash install.sh <destination-folder>", r.stderr)

    def test_rejects_destination_that_is_a_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "not-a-folder"
            dest.write_text("keep me")
            r = self.run_script(str(dest))
            self.assertEqual(r.returncode, 2)
            self.assertIn(f"install.sh: not a folder: {dest}", r.stderr)
            self.assertEqual(dest.read_text(), "keep me")

    def test_installs_into_a_new_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills-out"
            r = self.run_script(str(dest))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(any(dest.iterdir()))


if __name__ == "__main__":
    unittest.main()