# Fuentes primarias consultadas
- [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
- [https://www.isa.org/documents/d/isa-public/isa-62443-3-2-preview](https://www.isa.org/documents/d/isa-public/isa-62443-3-2-preview)

Contenido original, sin imágenes o materiales ajenos.

## Verificación v3
- [ISA/IEC 62443-3-2: zonas y conductos y evaluación de riesgo; NIST fig. 16 distingue marcos Purdue y 62443.](https://www.isa.org/web/acom/article/industrial-control-systems-certification)
- Grupos por requisitos comunes, no equivalencia rígida a niveles; ejemplo conceptual sin configuración real.
- Coincidencia de enfoque con bibliografía citada; no se acreditó una consigna de examen específica. Modelo estructural ejecutado correctamente.

## Cotejo final de producción, 27/12/2026
- [ANSI/ISA-62443-3-2-2020, descripción oficial](https://www.isa.org/standard/isa-62443-3-2) y [vista previa, definiciones y requisitos](https://www.isa.org/getmedia/661c718f-8e64-446d-acf9-2c6286db1b33/isa-62443-3-2-preview.pdf#page=3): agrupar activos por requisitos comunes de seguridad; agrupar canales en conductos y evaluar riesgo por zona/conducto.
- [NIST SP 800-82 Rev. 3](https://csrc.nist.gov/pubs/sp/800/82/r3/final), cap. 5, [segmentación e aislamiento, PDF pp. 88–89](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf#page=88) y [controles, PDF p.119](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf#page=119). Rev. 4 todavía borrador indicado por NIST. Segmentación e aislamiento apoyan defensa en profundidad y seguridad operacional; límites por función y riesgo, mediación en zona intermedia como ejemplo conceptual, no obligación de una topología única. El esquema no representa una configuración real ni acredita cumplimiento normativo.
- Cotejo con materia técnica industrial: no se identificó material específico de examen; se usa bibliografía primaria. Prueba estructural independiente en qa_segmentacion.py.
