# Changelog

What changed in each release, newest first. Versions follow [Semantic Versioning](https://semver.org).

## [v0.2.0](https://github.com/mateopinto56-go/skills-es/releases/tag/v0.2.0) - 2027-01-01

`install.sh` says which of your copies are an older version, and `--update` replaces the ones you did not edit. The skills are the same as in v0.1.1.

### What was wrong

- `install.sh` printed `skip (exists)` for every skill that was already there, with the new text or with an old one. If you installed v0.1.0 and later ran the installer of v0.1.1, you still have the old skills, and the installer did not tell you. One of them is the `historial-sql` that does not say how to copy a database in use, and a plain `cp` can leave a damaged copy.
- The README did not say how to update. In a clone from the time of v0.1.0, `git pull` stops with an error about divergent branches, because the history of `main` was rewritten after that release.
- A folder with the name of a skill and no `SKILL.md` inside looked installed.

### What changes

- For each skill that is already there, `install.sh` says if it is `up to date`, an `older version`, or `kept`. A skill is kept when it is different and it is not an earlier version from this repository: you edited it, or it is a link. Without `--update` it changes none of them.
- `install.sh --update` replaces the `SKILL.md` of the ones that are an older version, and only those. It leaves any other file that you have in the folder of the skill.
- For the ones it keeps, it prints the command that compares yours with the new one.
- It recognises an older version by the git history. From a ZIP or a shallow clone it cannot, so it keeps every copy that is different.
- The README has the steps to update, and they also work in a clone from the time of v0.1.0.

### What you need to do

- In your clone, or in a new one: `git fetch && git checkout -q origin/main`, and then `bash install.sh --update` with the folder where you installed the skills.
- To take the new version of a skill that was kept, move your folder out of the skills folder and run `install.sh` again. Then copy your changes back.
- If a script of yours reads `skip (exists)`, that line is now one of the ones above, or `skip (exists, but has no SKILL.md)`.

## [v0.1.1](https://github.com/mateopinto56-go/skills-es/releases/tag/v0.1.1) - 2026-12-23

Fixes one instruction that could give you a damaged copy of a database, and three errors in `install.sh`. All are present in v0.1.0.

### What was wrong

- `historial-sql` said to work on a copy if the database was in use, and did not say how. A plain `cp` of an open SQLite database can be corrupt or miss the latest data.
- With `$DB` empty, the commands of `historial-sql` opened a temporary database, and it looked as if there was no history. On macOS the same happened with `.tables` if the database was in WAL mode, no program had it open and its `-wal` and `-shm` files were gone.
- `commits-claros` and `pr-pequeno` used `Cierra #12`. GitHub only reads the English words, so the issue stayed open.
- `commits-claros` used `git commit --amend` to fix a message. It also adds whatever you have staged.
- `install.sh` could copy the skills to the wrong folder if `CDPATH` was set, and stopped halfway if it found a broken link with the name of a skill. If a copy was cut halfway, the next run took it as installed.

### What changes

- `historial-sql` now copies with SQLite's `.backup` into a new temporary folder, stops if `$DB` is empty, and counts days in local time. It lists the tables with a query that gives an error when the database cannot be opened, and says what to do then on macOS.
- The examples use `Closes #12`.
- `commits-claros` uses `git commit --amend --only`. It also says how to include new files with `git add -p` and how to unstage a file before the first commit.
- `changelog`, `cierre-con-evidencia` and `ios-simulator-xcode` have small corrections.
- `install.sh --help` works, and a destination that is not a folder is refused.

### What you need to do

- `install.sh` never overwrites a skill you already have. To update, move the old folders `historial-sql`, `commits-claros`, `pr-pequeno`, `changelog`, `cierre-con-evidencia` and `ios-simulator-xcode` out of the way, get v0.1.1 and run its `install.sh`. If you edited them, copy your changes back.

Thanks to @omkar31official-stack for `install.sh --help` and the check of the destination, and to @SreekarBharadwaz for the test that compares the skill tables with the folders.

## [v0.1.0](https://github.com/mateopinto56-go/skills-es/releases/tag/v0.1.0) - 2026-12-11

### What's Changed
- Add commits-claros skill ([#1](https://github.com/mateopinto56-go/skills-es/pull/1))
- skills-es ([#4](https://github.com/mateopinto56-go/skills-es/pull/4))
- chore(deps): bump actions/checkout from 4 to 7 by dependabot[bot] ([#3](https://github.com/mateopinto56-go/skills-es/pull/3))
- chore(deps): bump actions/setup-python from 5 to 7 by dependabot[bot] ([#2](https://github.com/mateopinto56-go/skills-es/pull/2))
- Add reporte-de-error skill ([#5](https://github.com/mateopinto56-go/skills-es/pull/5))
- Add pr-pequeno skill ([#6](https://github.com/mateopinto56-go/skills-es/pull/6))
- Add revisar-pr skill ([#7](https://github.com/mateopinto56-go/skills-es/pull/7))
- Add changelog skill ([#8](https://github.com/mateopinto56-go/skills-es/pull/8))
- Add CONTRIBUTING guide ([#9](https://github.com/mateopinto56-go/skills-es/pull/9))
- docs: add FUNDING.yml and an install-for-you link ([#18](https://github.com/mateopinto56-go/skills-es/pull/18))
