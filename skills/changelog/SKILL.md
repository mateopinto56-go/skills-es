---
name: changelog
description: "Mantener un CHANGELOG que la gente usuaria lea: entradas por versión, agrupadas por tipo, escritas desde el efecto y con avisos claros de cambios incompatibles. Úsala al preparar una versión, al fusionar un cambio visible o cuando el historial de commits no basta para saber qué cambió."
---

# Changelog útil

El historial de commits cuenta cómo se hizo; el changelog cuenta qué cambia para quien usa el proyecto.

## Formato
```
## [Sin publicar]

## [2.0.0] - 2026-12-07
### Añadido
- Opción `--json` para leer el resultado desde scripts.
### Cambiado
- El tiempo de espera por defecto pasa de 10 s a 20 s.
### Corregido
- Las rutas con espacios ya no fallan al restaurar (#31).
### Eliminado
- **Incompatible:** se quita la opción `--old-format`, obsoleta desde 1.2.0. Bórrala de tus scripts antes de actualizar.
```
- La versión más nueva arriba, con fecha en formato AAAA-MM-DD.
- Secciones fijas: Añadido, Cambiado, Obsoleto, Eliminado, Corregido, Seguridad. Omite las vacías.
- Mantén una sección «Sin publicar» y mueve sus entradas al crear la versión.

## Cómo escribir cada entrada
- Describe el efecto para quien usa, no el cambio interno: «el informe carga el doble de rápido», no «refactor del parser».
- Una línea por cambio, empezando por lo que se nota. Enlaza el issue o el PR.
- Lo interno que no se nota (pruebas, CI, refactors) no entra.

## Cambios incompatibles
- Márcalos con **Incompatible:** al principio de la entrada y di qué hacer: «**Incompatible:** `config.yml` pasa a llamarse `settings.yml`; renómbralo antes de actualizar».
- Sube la versión mayor (versionado semántico) cuando haya alguno. Mientras el proyecto esté en 0.y.z no es obligatorio, pero avísalo igual.

## Rutina
1. Al fusionar un PR visible, añade su línea en «Sin publicar» en el mismo PR.
2. Al publicar, renombra la sección con la versión y la fecha, y crea una nueva vacía.
3. Copia la sección como notas de la versión en la plataforma donde publiques.
