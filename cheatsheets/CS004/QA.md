# CS004 — Álgebra de bloques — QA v1

**Estado:** candidata privada para aprobación visual expresa del propietario. No publicar ni versionar PNG en Git. Composición original generada por código (Pillow + mathtext). Formato 1080×1350 RGB, 4:5; logo de identidad exacto y paleta Intellecta provistos en la plantilla del proyecto. Fórmulas con alfa transparente real; sin arte ni diagramas copiados. Inspección de cada PNG a tamaño completo: contrastes, márgenes, anotaciones, ejes y numeración correctos. Revisión en móvil físico no ejecutada; la aprobación visual del propietario sigue pendiente.

## Referencias consultadas/identificadas

1. University of Washington, Xu Chen, *Lecture 2: Block Diagram Simplification*, series, parallel, feedback, moving summing and pickoff points: https://faculty.washington.edu/chx/teaching/fbintro/lec02-block-diagram-simplification/
2. University of Illinois Urbana-Champaign, ECE 486, *Block Diagram Reduction*: https://courses.grainger.illinois.edu/ece486/sp2025/documentation/handbook/lec05.html
3. UC Berkeley, EE C128/ME C134, *Reduction of Multiple Subsystems*, sección 5.2: https://bayen.berkeley.edu/sites/default/files/ee_c128_chapter_5.pdf

## Comprobaciones y límites

Cuatro láminas originales: serie, paralelo, lazo positivo/negativo; dos desplazamientos de sumadores; dos desplazamientos de tomas; un ejemplo completo. Diagramas trazados por coordenadas, con sentido de flechas, sumador con signos, puntos de toma y rama de realimentación. Se verificaron los cuatro desplazamientos: Y=G(U±V)=GU±GV; Y=GU±V=G(U±V/G); W=U=Y/G; W=Y=GU. Los inversos son algebraicos y requieren G invertible; no garantizan realización causal/estable. Ejemplo G₁=2, G₂=1/(s+1), H=1/2; producto G=2/(s+1), lazo negativo T=2/(s+2), polo −2, ganancia DC 1. Se aclara hipótesis LTI SISO y condiciones iniciales nulas, sin asumir estabilidad interna por cancelación.

QA_control.py ejecutó 12 identidades simbólicas, incluyendo ambos signos, más comprobaciones exactas del polo y ganancia. Resultado en QA.json. Revisión visual comprobó equivalencia de conexiones y etiquetas E, R, Y, U, V y W, ausencia de iconos/símbolos ambiguos.

## Evidencias reproducibles

- Fuente propia: generar.py; helpers comunes: ../style.py y ../control_style.py.
- Verificación: python ../QA_control.py (ejecutar desde carpeta de la reserva o ruta absoluta).
- Datos de verificación: QA.json.
- Identidad de artefactos:

- `CS004_01.png`: 60594 B, SHA-256 `4f6c96316d27976aff7310b8d50668b85e348669cea11aee1017a1e328bceee6`.
- `CS004_02.png`: 73788 B, SHA-256 `dd611e7800aab1ebcb7cd0508081849986114ce92aeb3f4baaf04ce9362ccdf8`.
- `CS004_03.png`: 68307 B, SHA-256 `fa21ca19cd31a278db4d467432eb0c5e309c7215f7eedd0df1679d8adf31cff5`.
- `CS004_04.png`: 79275 B, SHA-256 `6b356cb5a79628bcb3a38ac15e4dd610d406ef46c846881b54ec1cf7d148f206`.
