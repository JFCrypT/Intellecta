# EP021 · Qué es un PLC

**Guion canónico:** [guion.srt](guion.srt), 12 escenas de seis segundos nominales. La narración montada define el tiempo final. No utilizar este resumen como texto de síntesis.

## Concepto

Dos sensores informan al PLC si el agua está por debajo del mínimo (DI0, `NivelBajo`) o si está en el máximo o por encima (DI1, `NivelAlto`). La electroválvula normalmente cerrada se abre por DO0 al nivel bajo, se mantiene abierta entre niveles si estaba abierta y se cierra al leerse nivel alto y actualizar la salida. Si ya estaba cerrada, en la zona intermedia no arranca. El tanque se llena automáticamente, sin pulsador. No se modela vaciado, caudal real, ni seguridad.

## Animación

PLC genérico con riel DIN, CPU, bornes DI/DO y LEDs. Vistas del nivel bajo, medio y alto, mostrando memoria por rama Ladder, el scan, ST equivalente y tabla de estados físicamente posibles. Separar señal eléctrica y agua. Ver [procedimiento y fuentes](LEEME.md).
