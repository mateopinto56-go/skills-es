---
name: revision-independiente
description: Protocolo para revisar el trabajo de otra persona de forma independiente, sin heredar sus conclusiones. Úsala antes de aprobar una entrega, un cambio de código o un informe.
---
# Revisión independiente

Quien hace el trabajo no lo aprueba. El revisor recibe solo lo necesario y decide por evidencia.

## Qué recibe el revisor
- El **encargo original** y los **criterios de aceptación** escritos antes de empezar.
- El **resultado** (diff, archivos, informe) y la **evidencia** (comandos ejecutados, códigos de salida, registros).
- **No** recibe la conversación del autor ni su opinión sobre si quedó bien.

## Qué hace
1. Reproduce al menos una prueba por sí mismo; no se fía del «pasó» del autor.
2. Comprueba cada criterio de aceptación con un hecho observable.
3. Busca lo que falta: casos límite, archivos fuera del alcance, efectos relacionados.
4. Distingue lo **observado**, lo **inferido** y lo **pendiente de probar**.

## Veredicto
Una línea: `APRUEBA` o `RECHAZA`, la versión revisada (por ejemplo, el hash del commit) y la lista corta de motivos con evidencia. Un cambio posterior invalida el veredicto: se revisa de nuevo.
