---
name: reporte-de-error
description: "Escribir un reporte de error que otra persona pueda reproducir a la primera: pasos mínimos, resultado esperado frente a obtenido, entorno exacto y evidencia. Úsala al abrir un issue por un fallo, al pasar un error a otro equipo o al revisar un reporte que no se entiende."
---

# Reporte de error reproducible

Un reporte vale lo que tarda otra persona en ver el fallo en su máquina. Si necesita preguntarte algo, el reporte está incompleto.

## Antes de escribir
1. **Reprodúcelo tú otra vez.** Si no sale siempre, anota cuántas veces de cuántas (por ejemplo, 3 de 10).
2. **Busca si ya existe.** Revisa los issues abiertos y cerrados con las palabras del mensaje de error.
3. **Reduce el caso.** Quita pasos, datos y opciones hasta quedarte con lo mínimo que todavía falla. Un caso de 5 líneas se arregla antes que uno de 500.
4. **Prueba la última versión.** Si ya está arreglado ahí, dilo y no abras el reporte.

## Estructura
```
Título: <qué falla> al <acción> con <condición>

Pasos para reproducir
1. ...
2. ...

Resultado esperado
...

Resultado obtenido
... (mensaje de error copiado como texto, no como captura)

Entorno
- Versión: 2.4.1 (commit abc1234)
- Sistema: macOS 15.2 / Ubuntu 24.04
- Otros: Python 3.12, navegador, configuración relevante

Frecuencia: siempre / 3 de 10
Desde cuándo: funcionaba en 2.3.0
```

## Reglas
- **Un error por reporte.** Dos fallos en un reporte acaban con uno olvidado.
- **Hechos, no teorías.** Puedes añadir una sospecha al final, marcada como sospecha.
- **Texto antes que capturas.** Los errores y registros se copian como texto en un bloque de código para que se puedan buscar. Las capturas, solo para fallos visuales.
- **Registros acotados.** Pega las líneas alrededor del fallo, no el archivo entero; adjunta el completo si pesa mucho.
- **Limpia antes de pegar.** Quita claves, tokens, correos y datos personales de los registros y capturas.
- **Título que se pueda buscar.** «Error al exportar» no sirve; «La exportación a CSV pierde los acentos con codificación UTF-8» sí.

## Al revisar el reporte de otro
- Intenta reproducirlo solo con lo escrito. Si no puedes, pide exactamente lo que falta (versión, paso, dato), no «más información».
- Si lo reproduces, deja un comentario con tu entorno: confirma que no es algo local.

## Cierre
Cuando se arregle, enlaza el commit o el PR que lo resuelve y, si es posible, añade una prueba que habría detectado el fallo.
