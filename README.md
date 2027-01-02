English | [Español](README.es.md)

# skills-es

Ten skills in Spanish: small commits, pull request reviews, bug reports, and closing work with evidence. Each one is a short `SKILL.md`, for coding tools that load that format. They are in Spanish on purpose, for Spanish-speaking teams.

![Terminal: install.sh copies ten skills into a folder, and the first lines of commits-claros, in Spanish](docs/demo.gif)

| Skill | Use |
| --- | --- |
| `ios-simulator-xcode` | Build an iOS app and drive the simulator with `xcodebuild` and `simctl`. |
| `historial-sql` | Read-only SQL over a local SQLite session history to recall what happened. |
| `informe-de-pendientes` | Hand pending work to a non-technical person as a short table with verified links. |
| `revision-independiente` | Review someone else's work independently, by evidence. |
| `cierre-con-evidencia` | Do not claim "done" without separating created / valid / tested / reviewed / live. |
| `commits-claros` | Write small commits and messages that still make sense months later. |
| `reporte-de-error` | Write a bug report someone else can reproduce on the first try. |
| `pr-pequeno` | Prepare a small pull request that is easy to review. |
| `revisar-pr` | Review someone else's pull request quickly and usefully. |
| `changelog` | Keep a changelog people actually read. |

## Install

```sh
git clone https://github.com/mateopinto56-go/skills-es.git && cd skills-es
bash install.sh /path/to/skills
```

`/path/to/skills` is a placeholder: use the folder where your tool looks for `SKILL.md` skills (check its documentation). The installer creates the folder if it is missing and copies one subfolder per skill into it. If a skill is already there, it does not change it.

## Update

In your clone of skills-es, or in a new one, with the same folder as the first time:

```sh
git fetch && git checkout -q origin/main
bash install.sh --update /path/to/skills
```

It replaces the copies that are an earlier version without changes, and installs the skills that you do not have yet. If you edited one, it keeps yours and prints the command that compares it with the new one. Without `--update`, it only says which copies are older.

It recognises an earlier version by the git history. In a ZIP or a shallow clone (`--depth 1`) that history is missing, so it keeps every copy that is different.

## Tests

```sh
bash tests/run.sh
```

The tests check each skill's frontmatter (name equals folder, description present) and that no personal paths slipped in. They also check the installer and a few pieces of advice that were wrong once.

## License

MIT, see [LICENSE](LICENSE).

---

Want it set up for you? → [We install it for you](https://github.com/mateopinto56-go/agent-ops-toolkit/blob/main/docs/lo-instalamos.md?utm_source=github&utm_medium=readme&utm_campaign=skills-es)
