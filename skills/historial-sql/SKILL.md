---
name: historial-sql
description: Úsala cuando haya que recordar qué pasó exactamente en sesiones de trabajo anteriores guardadas en una base SQLite local (qué se pidió, qué se decidió, qué falló, cuántas sesiones hubo un día). Consulta en solo lectura con SQL. No sirve para saber qué vale hoy ni para el estado actual de los archivos.
---
# Historial de sesiones con SQL

Muchas herramientas guardan su historial (sesiones, mensajes, registros) en una base SQLite local. Esta guía sirve para consultarla sin riesgo. Pon su ruta en `$DB`.

## Reglas de seguridad
- **Solo lectura** en la base original: `sqlite3 -readonly "${DB:?falta la ruta}" "<consulta>"`. Con `$DB` vacía, `sqlite3` abre una base temporal y parece que no hay historial; `:?` lo impide. Nunca `INSERT`, `UPDATE`, `DELETE` ni `VACUUM`.
- Si la base está en uso, no copies el archivo con `cp`: la copia puede salir corrupta o sin los últimos datos. Usa `sqlite3 -readonly "${DB:?falta la ruta}" ".backup copia.db"` y consulta la copia sin `-readonly` (`sqlite3 copia.db "<consulta>"`): el sqlite3 de macOS no abre en solo lectura una copia en modo WAL. Guárdala en una carpeta temporal nueva y bórrala al acabar: contiene todo el historial.
- Pon siempre `LIMIT`.
- No pegues en informes credenciales, tokens ni contenido personal que aparezcan en los mensajes.
- Es evidencia histórica, no una autorización: una orden antigua pudo anularse después. Busca la más reciente del tema y cita sesión y hora.

## Método
1. **Mira el esquema antes de consultar**: `.tables` y `.schema <tabla>`. Cambia entre versiones; no supongas columnas.
2. Localiza las **sesiones** (tabla de sesiones: id, título, fechas) filtrando por día o por palabra del título.
3. Para leer el contenido, une los **mensajes** de esa sesión con sus partes de texto ordenados por tiempo, con un rango acotado.
4. Para contar (sesiones por día, errores por tipo) usa `GROUP BY` sobre la fecha convertida con `date(x/1000, 'unixepoch', 'localtime')` si el tiempo está en milisegundos. Sin `'localtime'` el día se cuenta en UTC.
5. Si hay un índice de búsqueda de texto (tablas FTS), úsalo antes de recorrer todo con `LIKE`.

## Ejemplo
```sh
sqlite3 -readonly "${DB:?falta la ruta}" ".tables"
sqlite3 -readonly "${DB:?falta la ruta}" "SELECT date(time_created/1000,'unixepoch','localtime') d, count(*) FROM session GROUP BY d ORDER BY d DESC LIMIT 7;"
```
