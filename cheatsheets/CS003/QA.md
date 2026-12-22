# CS003 — Tabla unilateral de Laplace — QA v1

**Estado:** candidata privada para aprobación visual expresa del propietario. No publicar ni versionar PNG en Git. Composición original generada por código (Pillow + mathtext). Formato 1080×1350 RGB, 4:5; logo de identidad exacto y paleta Intellecta provistos en la plantilla del proyecto. Fórmulas con alfa transparente real; sin arte ni diagramas copiados. Inspección de cada PNG a tamaño completo: contrastes, márgenes, anotaciones, ejes y numeración correctos. Revisión en móvil físico no ejecutada; la aprobación visual del propietario sigue pendiente.

## Referencias consultadas/identificadas

1. NIST DLMF §1.14(iii), definiciones, convergencia y tabla 1.14.4: https://dlmf.nist.gov/1.14#iii
2. MIT OCW 18.03SC, *Laplace Transform Table*, pares y propiedades; incluye condiciones 0⁻: https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/7cd4420bec1158300964f622948ec4d7_MIT18_03SCF11_laptable27.pdf
3. MIT OCW, *Troubles at the Origin*, tratamiento consistente de transformada unilateral con impulsos en el origen: https://ocw.mit.edu/courses/2-003-modeling-dynamics-and-control-i-spring-2005/eb8d1ae7630133c115cd95e3ac8b0875_laplacearticle.pdf

## Comprobaciones y límites

Las tres láminas separan pares elementales, trigonométricos/hiperbólicos/trasladados y seis propiedades de cálculo. El límite 0⁻ incluye toda el área del impulso en el origen. Se distingue escalón e impulso. Las señales están definidas para t≥0, la región de convergencia corresponde a la transformada de cada par sin cancelaciones. Los ejemplos exponenciales usan a real, ω>0 y n entero no negativo. Los términos iniciales de derivación se refieren a preiniciales; en presencia de discontinuidades se usa derivada generalizada. La restricción causal se indica para el retardo. La frase de la ROC está limitada a los pares racionales de esa tabla.

Se ejecutó QA_control.py: 14 pruebas de pares por cuadratura compleja en la ROC y seis de propiedades (incluyendo desplazamientos temporal y en s). El impulso se verifica por propiedad de muestreo de distribución. La cuadratura verifica casos definidos, no pretende probar teoremas generales. Se verificó analíticamente la ROC por comportamiento exponencial de la integral, y que el término n! es correcto para t^n. Resultados, error máximo e identidad de los PNG en QA.json.

## Evidencias reproducibles

- Fuente propia: generar.py; helpers comunes: ../style.py y ../control_style.py.
- Verificación: python ../QA_control.py (ejecutar desde carpeta de la reserva o ruta absoluta).
- Datos de verificación: QA.json.
- Identidad de artefactos:

- `CS003_01.png`: 91465 B, SHA-256 `686a7bb29ec996e74a91cb03a6c59c9d824b3f73e96286c9d55230f350e80a5d`.
- `CS003_02.png`: 103969 B, SHA-256 `60fd1d7617b21f14c525753f7f4cf20a4b176f6814aca9b0c59c8437eadd65b3`.
- `CS003_03.png`: 98940 B, SHA-256 `348e904ee69028505862844cdd83855b98ac4b38d68e31ba62071b3b15bea6e5`.
