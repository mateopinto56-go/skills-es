English | [Español](README.es.md)

# spanish-agent-skills

A small collection of **skills written in Spanish** for coding agents that load `SKILL.md` files (such as OpenCode). The skill content is in Spanish on purpose: that is their value, for Spanish-speaking teams and for agents that should answer in Spanish.

| Skill | Use |
| --- | --- |
| `ios-simulator-xcode` | Build an iOS app and drive the simulator with `xcodebuild` and `simctl`. |
| `opencode-historial-sql` | Read-only SQL over the local OpenCode session database to recall what happened. |
| `informe-de-pendientes` | Hand pending work to a non-technical person as a short table with verified links. |
| `revision-independiente` | Review someone else's work independently, by evidence. |
| `cierre-con-evidencia` | Do not claim "done" without separating created / valid / tested / reviewed / live. |
| `commits-claros` | Write small commits and messages that still make sense months later. |

## Install

```sh
git clone <this repo> && cd spanish-agent-skills
bash install.sh                      # copies into ~/.config/opencode/skills, never overwrites
bash install.sh /path/to/skills      # or another folder
```

## Tests

```sh
bash tests/run.sh
```

The tests check each skill's frontmatter (name equals folder, description present) and that no personal paths slipped in.

## License

MIT, see [LICENSE](LICENSE).
