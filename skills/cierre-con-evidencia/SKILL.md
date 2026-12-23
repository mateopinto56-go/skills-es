---
name: cierre-con-evidencia
description: Úsala antes de afirmar que algo está terminado, arreglado o funcionando. Obliga a separar los estados (creado, válido, probado, revisado, en producción) y a citar la evidencia del alcance exacto que se afirma.
---
# Cierre con evidencia

Antes de decir «listo», sitúa el trabajo en uno de estos estados y afirma solo el que puedes demostrar:

1. **Creado**: el archivo o cambio existe.
2. **Válido**: compila, pasa el linter o el análisis de sintaxis.
3. **Probado**: las pruebas pasaron, con el código de salida a la vista.
4. **Revisado**: una persona o un revisor distinto del autor lo aprobó.
5. **En producción**: está activo y se comprobó desde su entrada habitual.

## Reglas
- Una salida truncada o filtrada no demuestra éxito: revisa el código de salida y, si hace falta, el registro completo.
- Una prueba en un entorno aislado no demuestra el flujo completo: indica qué alcance cubrió.
- Un error de una herramienta no prueba que algo sea imposible: nombra el obstáculo concreto y prueba otra vía permitida.
- Cierra con una frase por cada afirmación y su evidencia (comando, archivo, hash). Lo no comprobado se declara como pendiente.
