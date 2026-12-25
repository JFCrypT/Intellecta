# Cotejo didáctico v2 (24/12/2026)

En preparación para nueva aprobación visual. Se conservan diagramas originales; títulos, definiciones, aplicaciones y fórmulas se especifican en revision_didactica.json. No hay aprobación de producción ni publicación.

- NIST [ICS](https://csrc.nist.gov/glossary/term/industrial_control_system), [OT](https://csrc.nist.gov/glossary/term/OT) y [DCS](https://csrc.nist.gov/glossary/term/distributed_control_system): jerarquía funcional, diferencia de arquitecturas. PLC y RTU pueden solaparse; HMI no es necesariamente el controlador.
- Error e=r-y bajo convención de realimentación negativa; ICS es parte de OT, no sinónimo. Ajuste de narración/storyboard/SRT en escena 2.

Comprobación: seis escenas por episodio, cuatro campos por escena; título ≤45 caracteres, definición y aplicación ≤85; fórmulas compatibles con MathText. Modelo original ejecutado sin error y ejemplos numéricos cotejados en Python cuando corresponden. No se verificó aún el nuevo montaje visual global.

## Revisión v3
Escena 6 reconstruida con diagrama Purdue 0–5 más DMZ industrial 3.5 (entre 3 y 4), nivel 5 como extensión; no pretende ser norma universal. Fuente NIST SP800-82r3 fig. 16 e ISA PERA/62443. Guion, storyboard y cues/SRT de escena 6 sincronizados provisionalmente. Render 6/6, inspección del diagrama a 1080×1920 y model.py PASS estructural. No prueba de instalaciones ni afirmación de cumplimiento normativo.
