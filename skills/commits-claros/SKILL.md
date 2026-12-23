---
name: commits-claros
description: "Escribir commits pequeños y mensajes que se entiendan seis meses después: un cambio por commit, asunto en imperativo de hasta 50 caracteres, cuerpo que explica el porqué. Úsala al hacer un commit, al partir un cambio grande en pasos revisables o al limpiar un historial antes de abrir un PR."
---

# Commits claros

Un commit es una frase de la historia del proyecto. Quien lea `git log` dentro de seis meses (a menudo tú) debe entender qué cambió y por qué sin abrir el diff.

## Antes de hacer commit
1. `git status` y `git diff --staged`: revisa lo que de verdad entra. Si hay archivos que no esperabas, sácalos con `git restore --staged <ruta>` (si el repo aún no tiene ningún commit, con `git rm --cached <ruta>`).
2. Pregúntate: ¿esto es **un** cambio? Si para describirlo necesitas «y» (arregla el login **y** renombra variables), son dos commits.
3. Si mezclaste cosas en el árbol de trabajo, marca antes los archivos nuevos con `git add -N <ruta>` (si no, se quedan fuera sin aviso) y sepáralas con `git add -p` y elige los trozos de cada cambio.
4. Pasa las pruebas rápidas. Un commit que rompe la compilación estorba al buscar errores con `git bisect`.

## El asunto (primera línea)
- Hasta **50 caracteres**, sin punto final.
- En imperativo y diciendo el efecto: `Corrige el redondeo del total`, no `Arreglos` ni `cambios varios`.
- Un prefijo opcional ayuda a filtrar: `docs:`, `test:`, `fix:`, `feat:`, `refactor:`, `chore:`. Elige un criterio y mantenlo en todo el repo.
- Prohibido: `wip`, `fix`, `update`, `asdf`, `cambios`.

## El cuerpo (si el asunto no basta)
- Deja una línea en blanco tras el asunto y corta a ~72 columnas.
- Cuenta el **porqué**: qué fallaba, qué alternativas descartaste, qué efecto secundario esperas. El qué ya lo dice el diff.
- Enlaza el issue cuando exista. En GitHub escribe la palabra en inglés, `Closes #12`: en español queda la mención, pero el issue no se cierra solo.

## Ejemplo
```
fix: evita dividir por cero en el promedio

Con una lista vacía, promedio() lanzaba ZeroDivisionError y
tumbaba el informe completo. Ahora devuelve None y el informe
muestra «sin datos» en esa fila.

Closes #12
```

## Tamaño
- Regla práctica: si no cabe en una descripción de dos líneas, es demasiado grande.
- Refactor y cambio de comportamiento van en commits distintos: así el diff del refactor se revisa rápido porque no debería cambiar nada observable.
- Formatear archivos enteros va solo, nunca mezclado con un arreglo.

## Corregir antes de compartir
- Último commit mal escrito y aún no subido: `git commit --amend --only` cambia solo el mensaje. Sin `--only` también entra lo que tengas preparado.
- Varios commits de apuntes: `git rebase -i origin/main` y combínalos con `fixup`.
- Una vez subido a una rama compartida, no reescribas la historia. Para deshacer algo ya publicado usa `git revert <commit>`.

## Cierre
Antes de subir, `git log --oneline origin/main..HEAD`: cada línea debe poder leerse sola y contar una cosa verdadera. Si alguna no, reescríbela.
