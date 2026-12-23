---
name: ios-simulator-xcode
description: Compilar una app iOS con Xcode y gestionar el simulador (listar, arrancar, instalar, lanzar, capturar pantalla) desde la línea de comandos. Úsala cuando haya que probar o capturar una app iOS en un Mac sin tocar dispositivos físicos.
---
# iOS Simulator con Xcode

Usa `xcodebuild` y `xcrun simctl`. Requiere Xcode instalado. Compruébalo con `xcodebuild -version`; `xcode-select -p` solo dice qué carpeta de desarrollo está elegida.

## Pasos
1. **Detecta** el proyecto o workspace (`xcodebuild -list`) y los simuladores disponibles (`xcrun simctl list devices available`).
2. **Elige un UDID explícito.** No uses `booted` si puede haber varios simuladores.
3. **Arranca**: `xcrun simctl boot <UDID>` y espera con `xcrun simctl bootstatus <UDID> -b`.
4. **Compila** para el simulador con una carpeta DerivedData propia:
   `set -o pipefail; xcodebuild -scheme <Esquema> -destination "id=<UDID>" -derivedDataPath build/dd build | tail -n 40`
   Con `pipefail` un error de compilación no se disfraza de éxito al canalizar la salida.
5. **Comprueba** el código de salida y que exista el `.app` en `build/dd/Build/Products/`. Lee su bundle identifier: `plutil -extract CFBundleIdentifier raw <ruta>.app/Info.plist`.
6. **Instala y lanza**: `xcrun simctl install <UDID> <ruta>.app` y `xcrun simctl launch <UDID> <bundle-id>`.
7. **Captura** cuando la app ya haya arrancado, a un archivo nuevo: `xcrun simctl io <UDID> screenshot salida.png`.

## Límites
- `simctl` no hace toques arbitrarios en la pantalla. Para interactuar usa pruebas XCTest/XCUITest del proyecto. No digas que pulsaste algo si solo abriste la app.
- No modifiques el proyecto ni sus ajustes de firma para una prueba de simulador: no hace falta firmar.
- Apaga el simulador al terminar si lo arrancaste tú: `xcrun simctl shutdown <UDID>`.
