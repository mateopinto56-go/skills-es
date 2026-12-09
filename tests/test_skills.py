import re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)

def parse_frontmatter(text):
    """Return the frontmatter block as {key: value}, or None if it is missing or malformed."""
    m = FRONT.match(text)
    if m is None:
        return None
    data = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        value = value.strip()
        if not sep or not value:
            return None
        if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key.strip()] = value
    if "name" not in data or "description" not in data:
        return None
    return data

class Skills(unittest.TestCase):
    def test_there_are_skills(self):
        self.assertGreaterEqual(len(SKILLS), 5)

    def test_frontmatter_and_name_matches_folder(self):
        for f in SKILLS:
            data = parse_frontmatter(f.read_text())
            self.assertIsNotNone(data, f"bad frontmatter: {f}")
            self.assertEqual(data["name"], f.parent.name)
            self.assertGreater(len(data["description"]), 40)

    def test_frontmatter_measures_only_the_description(self):
        body = "---\n" + "x" * 60 + "\n---\n"
        short = parse_frontmatter("---\nname: demo\ndescription: short\n" + body)
        self.assertIsNotNone(short)
        self.assertLessEqual(len(short["description"]), 40)
        empty = parse_frontmatter('---\nname: demo\ndescription: ""\n' + body)
        self.assertIsNotNone(empty)
        self.assertLessEqual(len(empty["description"]), 40)
        extra = parse_frontmatter("---\nname: demo\nlicense: MIT\ndescription: " + "d" * 50 + "\n---\n")
        self.assertIsNotNone(extra)
        self.assertEqual(extra["name"], "demo")

    def test_readmes_list_every_skill(self):
        for readme in ("README.md", "README.es.md"):
            text = (ROOT / readme).read_text()
            for f in SKILLS:
                self.assertIn(f"`{f.parent.name}`", text, f"{readme} misses {f.parent.name}")

    def test_no_personal_paths(self):
        for f in ROOT.rglob("*.md"):
            self.assertNotRegex(f.read_text(), r"/Us[e]rs/|/Vol[u]mes/", str(f))

if __name__ == "__main__":
    unittest.main()
