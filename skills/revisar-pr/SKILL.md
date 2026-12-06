---
name: revisar-pr
description: "Revisar el pull request de otra persona de forma útil y rápida: entender el objetivo, probar el cambio, mirar lo que importa y escribir comentarios que se puedan resolver. Úsala cuando te piden revisión, cuando un PR lleva días esperando o cuando tus revisiones generan discusiones largas."
---

# Revisar un pull request

Revisar bien es encontrar lo que importa y decirlo de forma que el autor pueda arreglarlo sin adivinar.

## 1. Entiende antes de leer código
- Lee el título, la descripción y el issue enlazado. Si no sabes qué problema resuelve, pregúntalo antes de comentar líneas.
- Mira el tamaño. Si es enorme, propón partirlo antes de revisarlo a medias.

## 2. Pruébalo
- Baja la rama y sigue los pasos de «cómo probarlo». Si no los hay, pídelos.
- Comprueba que las pruebas nuevas fallan sin el cambio y pasan con él.

## 3. Qué mirar, en este orden
1. **Hace lo que dice:** el comportamiento coincide con el objetivo, también en casos límite (vacío, nulo, muy grande, error de red).
2. **Riesgos:** entradas del usuario sin validar, permisos, secretos en el código, migraciones sin vuelta atrás.
3. **Pruebas:** cubren el caso principal y al menos un caso de error.
4. **Claridad:** nombres que explican, funciones cortas, comentarios que dicen el porqué.
5. **Estilo:** lo que el formateador o el linter no detecten. Lo que sí detectan, déjalo a la máquina.

## 4. Comentarios que se pueden resolver
- Marca el tipo al principio: **bloqueante**, **sugerencia** o **pregunta**. Así el autor sabe qué es obligatorio.
- Di qué falla, por qué importa y cómo lo arreglarías: «Con una lista vacía esto lanza un error en la línea 42; un `if not items: return []` al principio lo evita».
- Habla del código, no de la persona: «esta función hace dos cosas», no «hiciste esto mal».
- Si algo está bien resuelto, dilo en una línea. Ayuda a saber qué conservar.
- Si un hilo pasa de tres respuestas, propón hablarlo y deja el resumen escrito en el PR.

## 5. Decide
- **Aprueba** cuando cumple el objetivo, las pruebas pasan y no quedan bloqueantes. Las sugerencias no frenan la aprobación.
- **Pide cambios** solo por bloqueantes, y lístalos en el comentario final.
- No exijas tu forma preferida de escribir algo que ya es correcto.

## 6. Tiempo de respuesta
- Responde en menos de un día hábil, aunque sea para decir cuándo lo revisarás.
- En la segunda pasada, mira solo los commits nuevos y cierra los hilos resueltos.
