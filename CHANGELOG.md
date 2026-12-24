# Changelog

What changed in each release, newest first. Versions follow [Semantic Versioning](https://semver.org).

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
