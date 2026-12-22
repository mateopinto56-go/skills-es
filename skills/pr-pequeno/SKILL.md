---
name: pr-pequeno
description: "Preparar un pull request pequeño y fácil de revisar: un objetivo, menos de ~400 líneas, descripción con el porqué y cómo probarlo, y la propia revisión antes de pedir la de otros. Úsala al abrir un PR, al partir un cambio grande en varios o cuando un PR lleva días sin revisar."
---

# Pull request pequeño y revisable

La revisión es el cuello de botella de casi todos los equipos. Un PR pequeño se revisa hoy; uno enorme se aprueba sin leer o se queda semanas abierto.

## Antes de abrirlo
1. **Un objetivo.** Si el título necesita «y», son dos PR.
2. **Tamaño.** Apunta a menos de ~400 líneas cambiadas sin contar archivos generados. Si te pasas, parte el trabajo:
   - primero el refactor sin cambio de comportamiento,
   - luego el cambio en sí,
   - al final la limpieza (borrar código viejo, renombrados).
3. **Actualiza la rama** con la principal y resuelve conflictos tú, no quien revisa.
4. **Pasa las pruebas y el linter en local.** No uses la CI de quien revisa como tu primera prueba.
5. **Revísate primero.** Lee tu propio diff en la vista del PR, como si fuera de otra persona. Quita depuraciones, código comentado y cambios de formato que no tocan al objetivo.

## La descripción
```
## Qué
Una o dos frases con el cambio visible.

## Por qué
El problema o el issue (Closes #123).

## Cómo probarlo
1. pasos concretos
2. resultado esperado

## Notas para quien revisa
Dónde mirar con más cuidado, qué decidiste no hacer y por qué.
```
- En GitHub, deja `Closes` en inglés: en español el issue no se cierra solo. Tampoco se cierra si el PR no va a la rama por defecto del repositorio.
- Añade capturas o un vídeo corto solo si cambia algo visual.
- Si el PR depende de otro, enlázalo y dilo en la primera línea.

## Mientras se revisa
- Responde a cada comentario: con un commit que lo arregle o con una razón. No dejes hilos sin respuesta.
- Haz commits nuevos durante la revisión en lugar de reescribir la historia, para que quien revisa vea solo lo que cambió desde su última pasada. Ordena el historial al final si el repo lo pide.
- Si la discusión crece, propón una llamada corta y deja el resumen escrito en el PR.

## Señales de que hay que partirlo
- Quien revisa pide «¿podemos hablar de este PR?» antes de comentar línea a línea.
- Toca más de tres áreas del código que no tienen relación.
- La descripción necesita una lista de más de cinco puntos para explicar qué hace.

## Cierre
Fusiona solo con la CI en verde y la aprobación requerida. Borra la rama después y comprueba que el issue enlazado se cerró.
