import re, unittest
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

if __name__ == "__main__":
    unittest.main()