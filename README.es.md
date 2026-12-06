[English](README.md) | Español

# spanish-agent-skills

Colección pequeña de **skills escritas en español** para agentes de programación que cargan archivos `SKILL.md` (como OpenCode). El contenido está en español a propósito: ese es su valor, para equipos hispanohablantes y agentes que deban responder en español.

| Skill | Uso |
| --- | --- |
| `ios-simulator-xcode` | Compilar una app iOS y manejar el simulador con `xcodebuild` y `simctl`. |
| `opencode-historial-sql` | SQL de solo lectura sobre la base local de sesiones de OpenCode para recordar qué pasó. |
| `informe-de-pendientes` | Entregar pendientes a una persona no técnica como una tabla corta con enlaces comprobados. |
| `revision-independiente` | Revisar el trabajo de otro de forma independiente, por evidencia. |
| `cierre-con-evidencia` | No decir «listo» sin separar creado / válido / probado / revisado / en producción. |
| `commits-claros` | Escribir commits pequeños y mensajes que se entiendan meses después. |

## Instalación

```sh
git clone <este repositorio> && cd spanish-agent-skills
bash install.sh                      # copia en ~/.config/opencode/skills, sin sobrescribir
bash install.sh /ruta/a/skills       # u otra carpeta
```

## Pruebas

```sh
bash tests/run.sh
```

Las pruebas comprueban el encabezado de cada skill (el nombre coincide con la carpeta, hay descripción) y que no se colaron rutas personales.

## Licencia

MIT, ver [LICENSE](LICENSE).
