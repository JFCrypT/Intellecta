# CS007 — PLC Ladder y ST · revisión privada v1

**Estado actual (25/12/2026, 06:54 AR):** aprobada, publicada y archivada; 3 PNG 1080 × 1350 RGB (4:5), reproducción exacta por SHA-256 y verificación final de 8/8 transiciones, secuencia de seis lecturas y prioridad del máximo 2/2. IEC 61131-3:2025 ficha oficial cotejada. IG 3/3 láminas comprobadas visualmente y TikTok Studio Everyone con caption exacto. Carrusel sin música por automatización. [Recibo](PUBLICACION.json).

## Verificación
- Lámina 1: diagrama didáctico de tanque con agua entre dos umbrales, válvula de entrada, dos señales de condición B/A desde sensores al PLC y orden DO0 de retorno a válvula. B=NivelBajo indica bajo mínimo, A=NivelAlto indica máximo alcanzado; entre sensores B=A=0. Las líneas son flujos lógicos, no un cableado. Símbolos de NO, NC, bobina normal; distinción lógica/física; ciclo de ejemplo de lectura, evaluación de redes y actualización de salida.
- Lámina 2: primer rung posee NC de NivelAlto antes de dos ramas paralelas NO de NivelBajo y NO de Llenando; las ramas se unen antes de bobina normal Llenando. Segundo rung con NO de Llenando actualizado y bobina Valvula. Con estas variables BOOL, la expresión ST es:
  ```iecst
  Llenando := NOT NivelAlto AND (NivelBajo OR Llenando);
  Valvula := Llenando;
  ```
  Un programa alternativo u otro; no ambos en simultáneo. Memoria anterior leída en RHS antes de asignar y nueva memoria leída en el segundo rung/asignación. El diagrama no usa un bloque PID ni sustituye protecciones independientes.
- Lámina 3: tabla exhaustiva de 8 combinaciones (B,A,M), M nueva=NOT A AND (B OR M); Q=M nueva. La combinación física incoherente A=B=1 ordena cierre por prioridad del máximo. El modelo no diagnostica averías. El test compara tres implementaciones: propagación de ramas, ST equivalente y tabla del generador. 8/8 y secuencia 6 lecturas correctas, incluida prioridad en ambas incoherencias. Es lógica simulada, no compilación comercial de PLC ni ensayo de caudal/equipo.
- Inspección visual completa: corregidas etiquetas de contactos superpuestas antes de exportar; NO/NC/bobina y dos redes distinguibles, símbolos unidos al trazado, tabla y código legibles; reemplazados operadores Unicode no soportados por palabras lógicas. Logo y plantilla compartidos.

## Referencias
- [IEC 61131-3:2025, ficha oficial](https://webstore.iec.ch/en/publication/68533), identifica LD, ST, FBD. Consulta de ficha, no acceso al texto completo de pago.
- CODESYS, [contactos Ladder (serie, paralelo, negado)](https://content.helpme-codesys.com/en/CODESYS%20Ladder/_ld_cmd_insert_contact.html), [bobinas](https://content.helpme-codesys.com/en/CODESYS%20Ladder/_ld_cmd_insert_coil.html), [operadores y evaluación de expresiones ST](https://content.helpme-codesys.com/en/CODESYS%20Development%20System/_cds_st_expressions.html). Verificadas en documentación oficial.
- [Guion técnico EP032 de Intellecta](https://github.com/JFCrypT/Intellecta/blob/main/episodes/EP032/produccion/guion.md) y modelo público de ejemplo EP021/EP032. Diagramas originales mediante código; no marcas de PLC reales ni cableado físico.

## Reproducibilidad
`python CS007/generar.py`, `python CS007/test_cs007.py`, desde la carpeta del lote. Pillow y style.py compartido; fuente Inter y logo existentes. Fuente ST dibujada con DejaVu Sans Mono del sistema, no incrustada. MANIFEST.json registra productos y fuentes.
