# EP075 v1.1

## Escena 1 — ¿Cómo pasa un circuito a PCB?
El esquemático define las conexiones. La PCB las materializa en pistas de cobre. Seguimos un indicador LED alimentado a cinco volts. El esquema es conceptual; no fabricamos una placa.

## Escena 2 — Definí las conexiones
El pin uno alimenta la resistencia de trescientos treinta ohms y el LED vuelve a tierra. Con caída supuesta de dos volts, estimamos nueve coma cero nueve miliamperes y veintisiete coma veintisiete miliwatts de disipación. Verificá las fichas técnicas reales.

## Escena 3 — Símbolos y footprints
El símbolo representa la función y los pines. El footprint define huellas físicas y dimensiones. Asigná los encapsulados desde el esquemático y controlá las reglas eléctricas antes de actualizar la PCB.

## Escena 4 — Ubicá y ruteá la placa
Ubicamos los componentes y el contorno; unimos las redes correspondientes. Anchos y aislamiento dependen de la corriente y capacidad de fabricación.

## Escena 5 — Comprobaciones ERC y DRC
ERC revisa conexiones eléctricas. DRC revisa reglas físicas, distancias, cortos y conexiones faltantes. Ninguno garantiza por sí solo el funcionamiento del circuito.

## Escena 6 — Exportá archivos de fabricación
Generá Gerber de cobre, máscara, serigrafía y contorno según las capas necesarias. Generá los archivos de perforación e inspeccionalos. Fabricar es una etapa posterior.
