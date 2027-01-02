[English](README.md) | Español

# skills-es

Diez skills en español: commits pequeños, revisión de pull requests, reportes de error y cierre con pruebas. Cada una es un `SKILL.md` corto, para las herramientas de programación que cargan ese formato. Están en español a propósito, para equipos hispanohablantes.

![Terminal: install.sh copia diez skills en una carpeta, y los primeros renglones de commits-claros](docs/demo.gif)

| Skill | Uso |
| --- | --- |
| `ios-simulator-xcode` | Compilar una app iOS y manejar el simulador con `xcodebuild` y `simctl`. |
| `historial-sql` | SQL de solo lectura sobre un historial de sesiones en SQLite local para recordar qué pasó. |
| `informe-de-pendientes` | Entregar pendientes a una persona no técnica como una tabla corta con enlaces comprobados. |
| `revision-independiente` | Revisar el trabajo de otro de forma independiente, por evidencia. |
| `cierre-con-evidencia` | No decir «listo» sin separar creado / válido / probado / revisado / en producción. |
| `commits-claros` | Escribir commits pequeños y mensajes que se entiendan meses después. |
| `reporte-de-error` | Escribir un reporte de error que otra persona reproduzca a la primera. |
| `pr-pequeno` | Preparar un pull request pequeño y fácil de revisar. |
| `revisar-pr` | Revisar el pull request de otra persona de forma útil y rápida. |
| `changelog` | Mantener un changelog que la gente lea de verdad. |

## Instalación

```sh
git clone https://github.com/mateopinto56-go/skills-es.git && cd skills-es
bash install.sh /ruta/a/skills
```

`/ruta/a/skills` es un marcador: usa la carpeta donde tu herramienta busca skills `SKILL.md` (consulta su documentación). El instalador crea la carpeta si no existe y copia en ella una subcarpeta por skill. Si una skill ya está allí, no la cambia.

## Actualizar

En tu clon de skills-es, o en uno nuevo, con la misma carpeta que la primera vez:

```sh
git fetch && git checkout -q origin/main
bash install.sh --update /ruta/a/skills
```

Sustituye las copias que son una versión anterior sin cambios e instala las skills que aún no tengas. Si editaste una, deja la tuya y escribe la orden que la compara con la nueva. Sin `--update`, solo dice qué copias son antiguas.

Reconoce una versión anterior por la historia de git. En un ZIP o en un clon superficial (`--depth 1`) falta esa historia, así que deja como está toda copia que sea distinta.

## Pruebas

```sh
bash tests/run.sh
```

Las pruebas comprueban el encabezado de cada skill (el nombre coincide con la carpeta, hay descripción) y que no se colaron rutas personales. También comprueban el instalador y algunos consejos que antes estaban mal.

## Licencia

MIT, ver [LICENSE](LICENSE).

---

¿Lo quieres montado en tu equipo o negocio? → [Lo instalamos por ti](https://github.com/mateopinto56-go/agent-ops-toolkit/blob/main/docs/lo-instalamos.md?utm_source=github&utm_medium=readme&utm_campaign=skills-es)
