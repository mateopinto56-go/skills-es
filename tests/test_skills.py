import os, plistlib, re, shutil, sqlite3, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))

def frontmatter(text):
    """Keys of the block between the first two '---' lines, one per line, with surrounding quotes stripped."""
    lines = text.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        return {}
    keys = {}
    for line in lines[1:lines.index("---", 1)]:
        key, sep, value = line.partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if sep:
            keys[key.strip()] = value
    return keys

PERSONAL = re.compile(r"/Us[e]rs/|/Vol[u]mes/|/ho[m]e/[^/\s]+/|[A-Za-z]:\\Us[e]rs\\")

def personal_paths(text):
    """Line numbers that contain a personal home folder."""
    return [n for n, line in enumerate(text.splitlines(), 1) if PERSONAL.search(line)]

class Skills(unittest.TestCase):
    def test_there_are_skills(self):
        self.assertGreaterEqual(len(SKILLS), 5)

    def test_frontmatter_and_name_matches_folder(self):
        for f in SKILLS:
            keys = frontmatter(f.read_text())
            self.assertTrue({"name", "description"} <= keys.keys(), f"bad frontmatter: {f}")
            self.assertEqual(keys["name"], f.parent.name)
            self.assertGreater(len(keys["description"]), 40)
            files = {p.name for p in f.parent.iterdir()} - {".DS_Store"}
            self.assertEqual(files, {"SKILL.md"}, "install.sh --update only replaces SKILL.md")

    def test_frontmatter_reads_only_its_own_block(self):
        body = "# Demo\n\nText.\n\n---\n\nMore text after a rule, long enough to pass forty characters.\n"
        self.assertEqual(frontmatter("---\nname: demo\ndescription: short\n---\n" + body)["description"], "short")
        self.assertEqual(frontmatter('---\nname: demo\ndescription: ""\n---\n' + body)["description"], "")
        self.assertEqual(frontmatter("---\nname: demo\nlicense: MIT\ndescription: x\n---\n" + body)["name"], "demo")

    def test_readmes_list_every_skill(self):
        expected = {f.parent.name for f in SKILLS}
        for readme in ("README.md", "README.es.md"):
            text = (ROOT / readme).read_text(encoding="utf-8")
            names = set(re.findall(r"^\|\s*`([^`]+)`\s*\|", text, re.M))
            self.assertEqual(
                names,
                expected,
                f"{readme} mismatch: missing={sorted(expected - names)}, extra={sorted(names - expected)}",
            )

    def test_citation_has_the_version_of_the_changelog(self):
        latest = re.search(r"(?m)^## \[v([\d.]+)\]", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))[1]
        self.assertIn(f'version: "{latest}"\n', (ROOT / "CITATION.cff").read_text(encoding="utf-8"))

    def test_no_personal_paths(self):
        names = subprocess.run(
            ["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout.split("\0")
        hits = []
        for name in filter(None, names):
            data = (ROOT / name).read_bytes()
            if b"\0" in data:  # binary file
                continue
            hits += [f"{name}:{n}" for n in personal_paths(data.decode("utf-8", "replace"))]
        self.assertEqual(hits, [], "personal paths found")

    def test_personal_path_patterns(self):
        # Samples are built from parts so this file does not flag itself.
        for sample in ("/Us" + "ers/alice/project", "/ho" + "me/alice/project", "C:\\Us" + "ers\\alice\\project"):
            self.assertEqual(personal_paths(sample), [1], sample)
        self.assertEqual(personal_paths("bash install.sh /path/to/skills"), [])

def skill(name):
    return (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")

class Advice(unittest.TestCase):
    """Advice that was wrong once. These read the text; they do not run the commands."""

    def test_commit_skill_uses_a_closing_keyword_github_reads(self):
        text = skill("commits-claros")
        self.assertNotRegex(text, r"Cierra #\d")
        self.assertRegex(text, r"(?m)^Closes #12$")

    def test_pr_skill_uses_a_closing_keyword_github_reads(self):
        text = skill("pr-pequeno")
        self.assertNotRegex(text, r"Cierra #\d")
        self.assertIn("(Closes #123)", text)
        self.assertIn("si el PR no va a la rama por defecto", text)

    def test_sql_skill_copies_a_live_database_with_backup(self):
        text = skill("historial-sql")
        self.assertIn("no copies el archivo con `cp`", text)
        self.assertIn("carpeta temporal nueva: `.backup` sustituye sin avisar", text)
        self.assertIn('la copia sin `-readonly` (`sqlite3 "${C:?falta la copia}" "<consulta>"`)', text)
        self.assertIn("Bórrala al acabar", text)

    def test_sql_skill_explains_the_wal_database_macos_does_not_open(self):
        text = skill("historial-sql")
        self.assertIn("En macOS, `-readonly` tampoco abre la original si está en modo WAL", text)
        self.assertIn("«unable to open database file»", text)
        self.assertNotIn('" ".tables"', text)

    def test_sql_skill_counts_days_in_local_time(self):
        calls = re.findall(r"date\([^)]*'unixepoch'[^)]*\)", skill("historial-sql"))
        self.assertEqual(len(calls), 2, calls)
        for call in calls:
            self.assertRegex(call, r"'unixepoch',\s*'localtime'\)$")

    def test_ios_skill_checks_xcode_with_xcodebuild(self):
        text = skill("ios-simulator-xcode")
        self.assertIn("Compruébalo con `xcodebuild -version`", text)
        self.assertNotIn("instalado (`xcode-select -p`)", text)

    def test_changelog_example_follows_its_own_rules(self):
        example = skill("changelog").split("```")[1]
        self.assertRegex(example, r"(?m)^## \[[1-9]\d*\.0\.0\] - ")
        self.assertRegex(example, r"### Eliminado\n- \*\*Incompatible:\*\* ")

    def test_changelog_skill_names_the_initial_development_exception(self):
        rule = next(l for l in skill("changelog").splitlines() if l.startswith("- Sube la versión mayor"))
        self.assertIn("0.y.z", rule)

    def test_evidence_skill_description_lists_every_state(self):
        text = skill("cierre-con-evidencia")
        states = [s.lower() for s in re.findall(r"(?m)^\d\. \*\*(.+?)\*\*:", text)]
        self.assertEqual(len(states), 5, states)
        self.assertIn(f"({', '.join(states)})", frontmatter(text)["description"])

class InstallScript(unittest.TestCase):
    def run_script(self, *args, cwd=ROOT, env=None):
        return subprocess.run(
            ["bash", str(ROOT / "install.sh"), *args], cwd=cwd, env=env, capture_output=True, text=True
        )

    def tree(self, folder):
        return {p.relative_to(folder): p.read_bytes() for p in Path(folder).rglob("*") if p.is_file()}

    def test_help_exits_zero(self):
        for flag in ("-h", "--help"):
            r = self.run_script(flag)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("usage: bash install.sh [--update] <destination-folder>", r.stdout)

    def test_rejects_unknown_option(self):
        r = self.run_script("--bogus")
        self.assertEqual(r.returncode, 2)
        self.assertIn("usage: bash install.sh [--update] <destination-folder>", r.stderr)

    def test_rejects_destination_that_is_a_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "not-a-folder"
            dest.write_text("keep me")
            r = self.run_script(str(dest))
            self.assertEqual(r.returncode, 2)
            self.assertIn(f"install.sh: not a folder: {dest}", r.stderr)
            self.assertEqual(dest.read_text(), "keep me")

    def test_requires_a_destination(self):
        r = self.run_script()
        self.assertEqual(r.returncode, 2)
        self.assertIn("usage: bash install.sh [--update] <destination-folder>", r.stderr)

    def test_copies_every_skill(self):
        names = [f.parent.name for f in SKILLS]
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "a new folder"
            r = self.run_script(str(dest))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(sorted(r.stdout.splitlines()), [f"installed: {n}" for n in names])
            for f in SKILLS:
                self.assertEqual((dest / f.parent.name / "SKILL.md").read_bytes(), f.read_bytes())

    def test_second_run_changes_nothing(self):
        names = [f.parent.name for f in SKILLS]
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.run_script(tmp).returncode, 0)
            (Path(tmp) / names[0] / "SKILL.md").write_text("edited by the user")
            before = self.tree(tmp)
            r = self.run_script(tmp)
            self.assertEqual(r.returncode, 0, r.stderr)
            lines = r.stdout.splitlines()
            self.assertEqual([l for l in lines if l.startswith("kept")], [f"kept (not the same as the new one): {names[0]}"])
            self.assertEqual([l for l in lines if l.startswith("up to date")], [f"up to date: {n}" for n in names[1:]])
            self.assertEqual(self.tree(tmp), before)

    def test_relative_destination_is_resolved_from_the_callers_folder(self):
        for extra in ({}, {"CDPATH": "."}):
            with self.subTest(extra), tempfile.TemporaryDirectory() as tmp:
                r = self.run_script("out", cwd=tmp, env={**os.environ, **extra})
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertTrue((Path(tmp) / "out" / SKILLS[0].parent.name / "SKILL.md").is_file())
                self.assertFalse((ROOT / "out").exists())

    def test_broken_link_in_the_destination_is_skipped(self):
        first = SKILLS[0].parent.name
        with tempfile.TemporaryDirectory() as tmp:
            link = Path(tmp) / first
            link.symlink_to(Path(tmp) / "gone")
            r = self.run_script(tmp)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn(f"skip (exists, but has no SKILL.md): {first}", r.stdout)
            self.assertTrue(link.is_symlink())
            self.assertTrue((Path(tmp) / SKILLS[-1].parent.name / "SKILL.md").is_file())

    def test_a_copy_cut_halfway_is_finished_by_the_next_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest, fake = Path(tmp) / "out", Path(tmp) / "bin"
            fake.mkdir()
            # as with a full disk: the folder is created and its files are not
            (fake / "cp").write_text('#!/bin/sh\nmkdir "$3"\nexit 1\n')
            (fake / "cp").chmod(0o755)
            r = subprocess.run(["bash", str(ROOT / "install.sh"), str(dest)], env={**os.environ, "PATH": f"{fake}:{os.environ['PATH']}"}, capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            message = r.stderr
            r = self.run_script(str(dest))
            self.assertEqual(r.returncode, 0, r.stderr)
            for f in SKILLS:
                self.assertTrue((dest / f.parent.name / "SKILL.md").is_file(), f"{f.parent.name} is empty: {r.stdout}")
            self.assertIn("unfinished copy", message)


class UpdateCopies(unittest.TestCase):
    """install.sh over a copy of an older version, with a repository of two versions and one skill."""

    def git(self, folder, *args):
        env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull}
        me = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
        subprocess.run(["git", *me, *args], cwd=folder, env=env, check=True, capture_output=True, text=True)

    def commit(self, text, *args):
        (self.origin / "skills/demo/SKILL.md").write_text(text)
        self.git(self.origin, "add", ".")
        self.git(self.origin, "commit", "-qm", text.strip(), *args)

    def bash(self, *args):
        env = {**os.environ, "LC_ALL": "en_US.UTF-8" if sys.platform == "darwin" else "C.UTF-8"}
        return subprocess.run(["bash", *map(str, args)], cwd=self.tmp, env=env, capture_output=True, text=True)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.origin, self.clone, self.dest = self.tmp / "origin", self.tmp / "clone", self.tmp / "mis guías d'Ana"
        self.copy = self.dest / "demo/SKILL.md"
        (self.origin / "skills/demo").mkdir(parents=True)
        shutil.copy(ROOT / "install.sh", self.origin)
        self.git(self.origin, "init", "-q", "-b", "main")
        self.commit("start\n")
        self.commit("old\n")
        self.git(self.tmp, "clone", "-q", "origin", "clone")
        self.assertEqual(self.bash(self.origin / "install.sh", self.dest).returncode, 0)
        # The history of main was rewritten once, after v0.1.0: same texts, other commits.
        self.commit("old\n", "--amend", "--reset-author", "--date=2026-01-01T00:00:00")
        self.commit("new\n")

    def test_an_older_copy_is_reported_with_the_command_that_updates_it(self):
        mine = self.dest / "demo/notes.md"
        mine.write_text("mine")
        r = self.bash(self.origin / "install.sh", self.dest)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("older version: demo\n", r.stdout)
        self.assertEqual(self.copy.read_text(), "old\n")
        r = self.bash("-c", r.stdout.splitlines()[-1])
        self.assertEqual((r.returncode, r.stdout), (0, "updated: demo\n"), r.stderr)
        self.assertEqual(self.copy.read_text(), "new\n")
        self.assertEqual(mine.read_text(), "mine")
        self.assertEqual(sorted(p.name for p in self.dest.rglob("*")), ["SKILL.md", "demo", "notes.md"])

    def test_update_keeps_an_edited_copy_and_says_how_to_compare_it(self):
        self.copy.write_text("old\nmy line\n")
        r = self.bash(self.origin / "install.sh", "--update", self.dest)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("kept (not the same as the new one): demo\n", r.stdout)
        self.assertEqual(self.copy.read_text(), "old\nmy line\n")
        compare = re.search(r"compare: (.+)", r.stdout)[1]
        self.assertRegex(self.bash("-c", compare).stdout, r"(?m)^-my line$")

    def test_update_does_not_write_through_a_link(self):
        for link in (self.dest / "demo", self.copy):
            with self.subTest(link.name):
                target = self.tmp / f"elsewhere-{link.name}"
                link.rename(target)
                link.symlink_to(target)
                r = self.bash(self.origin / "install.sh", "--update", self.dest)
                self.assertIn("kept (not the same as the new one): demo\n", r.stdout, r.stderr)
                self.assertTrue(link.is_symlink())
                self.assertEqual(self.copy.read_text(), "old\n")
                link.unlink()
                target.rename(link)

    def test_update_keeps_the_copy_when_there_is_no_history_to_compare(self):
        (self.origin / ".git").rename(self.tmp / "history")  # as in a ZIP
        self.git(self.tmp, "clone", "-q", "--depth", "1", f"file://{self.tmp / 'history'}", "shallow")
        for source in (self.origin, self.tmp / "shallow"):
            r = self.bash(source / "install.sh", "--update", self.dest)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("kept (not the same as the new one): demo\n", r.stdout)
            self.assertEqual(self.copy.read_text(), "old\n")

    def test_the_update_steps_of_the_readmes_work_in_a_clone_from_before(self):
        for readme, path in (("README.md", "/path/to/skills"), ("README.es.md", "/ruta/a/skills")):
            with self.subTest(readme):
                text = (ROOT / readme).read_text(encoding="utf-8")
                steps = re.search(r"## (?:Update|Actualizar)\n.*?```sh\n(.*?)```", text, re.S)[1]
                self.assertIn(path, steps)
                shutil.copytree(self.clone, self.tmp / readme, symlinks=True)
                self.copy.write_text("old\n")
                r = self.bash("-ec", f'cd {readme}\n' + steps.replace(path, f'"{self.dest}"'))
                self.assertEqual((r.returncode, r.stdout), (0, "updated: demo\n"), r.stderr)
                self.assertEqual(self.copy.read_text(), "new\n")


class HistorySkill(unittest.TestCase):
    @unittest.skipUnless(shutil.which("sqlite3"), "needs sqlite3")
    def test_every_command_on_the_original_stops_without_a_path(self):
        text = skill("historial-sql")
        commands = [m.strip("`") for m in re.findall(r"`(?:C=|sqlite3 )[^`\n]+`|^sqlite3 .+$", text, re.M)]
        self.assertEqual(len(commands), 5, commands)
        env = {k: v for k, v in os.environ.items() if k not in ("DB", "C")}
        with tempfile.TemporaryDirectory() as tmp:
            for m in commands:
                for extra in ({}, {"DB": ""}):
                    r = subprocess.run(["bash", "-c", m.replace("<consulta>", "select 1")], cwd=tmp, env={**env, **extra}, stdin=subprocess.DEVNULL, capture_output=True, text=True)
                    self.assertNotEqual(r.returncode, 0, m)

    def run_command(self, command, db, cwd):
        env = {**os.environ, "DB": str(db), "TMPDIR": str(cwd)}
        return subprocess.run(["bash", "-c", command], cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True)

    def database(self, path, table):
        """A database in WAL mode with one table and one row, closed."""
        db = sqlite3.connect(path)
        db.execute("pragma journal_mode=wal")
        db.execute(f"create table {table}(id)")
        db.execute(f"insert into {table} values(1)")
        db.commit()
        db.close()

    @unittest.skipUnless(shutil.which("sqlite3"), "needs sqlite3")
    def test_the_backup_command_leaves_an_existing_copy_alone(self):
        command = next(m for m in re.findall(r"`([^`]+)`", skill("historial-sql")) if "sqlite3" in m and ".backup" in m)
        with tempfile.TemporaryDirectory() as tmp:
            source, mine = Path(tmp) / "h.db", Path(tmp) / "copia.db"
            self.database(source, "session")
            self.database(mine, "facturas")
            live = sqlite3.connect(source)  # in use, as in the skill
            live.execute("insert into session values(2)")
            live.commit()
            r = self.run_command(command, source, tmp)
            live.close()
            self.assertEqual(r.returncode, 0, r.stderr)
            left = sqlite3.connect(mine)
            self.assertEqual(left.execute("select name from sqlite_master").fetchall(), [("facturas",)])
            left.close()
            copy = sqlite3.connect(r.stdout.strip())
            self.assertEqual(copy.execute("select count(*) from session").fetchone(), (2,))
            copy.close()

    @unittest.skipUnless(shutil.which("sqlite3"), "needs sqlite3")
    def test_the_first_command_never_looks_like_an_empty_history(self):
        command = re.search(r"^sqlite3 .+$", skill("historial-sql"), re.M)[0]
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "h.db"
            self.database(source, "session")
            r = self.run_command(command, source, tmp)
            self.assertTrue(r.returncode != 0 or "session" in r.stdout, r)


class CommitSkill(unittest.TestCase):
    """Runs the git commands of commits-claros in a throwaway repository."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git("init -q")

    def git(self, args, stdin=""):
        env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_EDITOR": "true"}
        me = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
        return subprocess.run(["git", *me, *args.split()], cwd=self.repo, env=env, input=stdin, capture_output=True, text=True)

    def commands(self, start, *prefixes):
        """The git commands, without the word git, of the line of the skill that starts with `start`."""
        line = next(l for l in skill("commits-claros").splitlines() if l.startswith(start))
        return [m for m in re.findall(r"`git ([^`]+)`", line) if m.startswith(prefixes)]

    def test_rewording_the_last_commit_leaves_staged_files_out(self):
        (self.repo / "one.txt").write_text("1")
        self.git("add one.txt")
        self.git("commit -qm wrong")
        (self.repo / "other.txt").write_text("2")
        self.git("add other.txt")
        command = self.commands("- Último commit mal escrito", "commit")[0]
        self.assertEqual(self.git(command + " -m right").returncode, 0)
        self.assertEqual(self.git("log --format=%s").stdout, "right\n")
        self.assertEqual(self.git("ls-tree --name-only HEAD").stdout.split(), ["one.txt"])
        self.assertEqual(self.git("diff --cached --name-only").stdout.split(), ["other.txt"])

    def test_a_new_file_enters_a_commit_picked_by_pieces(self):
        (self.repo / "old.txt").write_text("a\n")
        self.git("add old.txt")
        self.git("commit -qm one")
        (self.repo / "old.txt").write_text("a\nb\n")
        (self.repo / "new.txt").write_text("new\n")
        for m in self.commands("3. ", "add"):
            self.assertEqual(self.git(m.replace("<ruta>", "new.txt"), "y\n" * 9).returncode, 0, m)
        self.assertEqual(self.git("diff --cached --name-only").stdout.split(), ["new.txt", "old.txt"])

    def test_a_file_can_be_unstaged_before_the_first_commit(self):
        (self.repo / "extra.txt").write_text("x")
        self.git("add extra.txt")
        codes = [self.git(m.replace("<ruta>", "extra.txt")).returncode for m in self.commands("1. ", "restore", "rm")]
        self.assertIn(0, codes, "no command of the skill works without a first commit")
        self.assertEqual(self.git("ls-files").stdout, "")
        self.assertTrue((self.repo / "extra.txt").exists())


class IosSimulatorSkill(unittest.TestCase):
    @unittest.skipUnless(sys.platform == "darwin", "needs the macOS plist tools")
    def test_bundle_id_command_reads_a_relative_app_path(self):
        text = (ROOT / "skills/ios-simulator-xcode/SKILL.md").read_text(encoding="utf-8")
        command = re.search(r"bundle identifier: `([^`]+)`", text).group(1)
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp) / "build/dd/A.app"
            app.mkdir(parents=True)
            (app / "Info.plist").write_bytes(plistlib.dumps({"CFBundleIdentifier": "com.example.app"}))
            command = command.replace("<ruta>", "build/dd/A")
            r = subprocess.run(command.split(), cwd=tmp, capture_output=True, text=True)
            self.assertEqual(r.stdout.strip(), "com.example.app", r.stderr)


if __name__ == "__main__":
    unittest.main()