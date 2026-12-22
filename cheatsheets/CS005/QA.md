# CS005 — Modelos de primer y segundo orden — QA v1

**Estado:** candidata privada para aprobación visual expresa del propietario. No publicar ni versionar PNG en Git. Composición original generada por código (Pillow + mathtext). Formato 1080×1350 RGB, 4:5; logo de identidad exacto y paleta Intellecta provistos en la plantilla del proyecto. Fórmulas con alfa transparente real; sin arte ni diagramas copiados. Inspección de cada PNG a tamaño completo: contrastes, márgenes, anotaciones, ejes y numeración correctos. Revisión en móvil físico no ejecutada; la aprobación visual del propietario sigue pendiente.

## Referencias consultadas/identificadas

1. University of Michigan, *Control Tutorials for MATLAB and Simulink: Introduction – System Analysis*, apartados de primer y segundo orden, constantes de tiempo y sobreimpulso: https://ctms.engin.umich.edu/CTMS/index.php?example=Introduction&section=SystemAnalysis
2. Katsuhiko Ogata, *Modern Control Engineering*, 5.ª ed., cap. 5 (análisis de respuesta transitoria y estacionaria; modelos canónicos). Referencia bibliográfica de contexto; la comprobación web se hizo con el material académico de Michigan y los cálculos propios.

## Comprobaciones y límites

Cuatro láminas. Primer orden G(s)=K/(τs+1), τ>0, K≠0, polo −1/τ. Escalón de amplitud 1 con condiciones iniciales nulas: y(τ)/K=1−e⁻¹≈0,632; y(4τ)/K≈0,982. Segundo orden G(s)=Kωn²/(s²+2ζωn s+ωn²) sin ceros, K≠0, ωn>0. Identifica K salida/entrada, ωn rad/s y ζ adimensional; los términos de ecuación característica se identifican algebraicamente. Se calculan y dibujan polos normalizados para ζ=0,0,25,1,2; la distinción de estabilidad asintótica es explícita, ζ<0 implica polos inestables. Las curvas simuladas con scipy.signal.step para K=1, ωn=1 y cero estados iniciales se representan con escala normalizada. ωd, tp y Mp solo se aplican a 0<ζ<1. La interpretación de frecuencia natural en Hz se distingue mediante fn=ωn/2π.

QA_control.py comparó scipy.signal.step con soluciones cerradas de primer orden y los cuatro regímenes; verificó polos con raíces del polinomio y fórmula, y tiempo al pico/sobreimpulso en ζ=0,25 (resultado QA.json). No se afirma ensayo en hardware. Visualmente se verificaron ejes adimensionales, escala compartida, leyenda legible y coincidencia con los parámetros.

## Evidencias reproducibles

- Fuente propia: generar.py; helpers comunes: ../style.py y ../control_style.py.
- Verificación: python ../QA_control.py (ejecutar desde carpeta de la reserva o ruta absoluta).
- Datos de verificación: QA.json.
- Identidad de artefactos:

- `CS005_01.png`: 86587 B, SHA-256 `eeab4dc48bb0fdfaf811e52823a5ab857d5dc32f206dcfb3f6aa030b16ddd911`.
- `CS005_02.png`: 92505 B, SHA-256 `3c19fa50bb025ce052272e81cb3e69b65a0db927c6124f64abc17888f99fe118`.
- `CS005_03.png`: 83611 B, SHA-256 `553ea7053eb990bee26657e3654679992b5a3c0d57522fd4c6573c8db2371ba7`.
- `CS005_04.png`: 80462 B, SHA-256 `1026a82df822d51f7fa00b826a8e72859f8ea7069c35f27be1dc7c88f53d597d`.
