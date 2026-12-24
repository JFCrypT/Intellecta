# QA previo EP031

Butterworth SciPy y composición compleja de ramas PASS
Movimiento: PASS

7 PNG RGB 1080×1920, integridad SHA-256, 19 cues, duración provisional 85.92s. Sin voz ni montaje.

Concordancia indirecta con cheatsheets/CS001/QA.md: cascada PA/PB, ramas paralelas sumadas complejamente, Butterworth; ejemplos propios. No se afirma nueva lectura directa del original.

- Cotejo directo con material privado Filtros activos 2026, clasificación pp.7–10, Sallen–Key pp.15–19, ejemplos y cascadas pp.20–41; no se reproduce material docente.

## Revisión didáctica (24/12/2026)
Siete escenas, siete definiciones y siete expresiones matemáticas, alineadas con el modelo original y las curvas calculadas. PB/PA Butterworth de orden 2: se explicita s=jω y ωc=2πfc. Composición de pasa banda PA50→PB200 (producto de funciones de transferencia) y rechazo PB50+PA200 (suma compleja mediante sumador activo), sin conexión directa de salidas. El modelo produce módulos PB50=[0,987441; 0,242536; 0,010000], PA200=[0,010000; 0,242536; 0,987441], pasa banda=[0,157983; 0,941176; 0,157983] y rechazo=[0,978450; 0,352941; 0,978450] para [20,100,500] Hz. SciPy y cálculo explícito: PASS. La fórmula general de cascadas de orden 4 y 8 usa 2 y 4 secciones de segundo orden (sin cancelaciones), con parámetros de diseño propios por sección; no supone que repetir idénticas células logre un Butterworth de orden superior. Cotejo indirecto con CS001/QA.md, no se afirma nueva lectura de la cátedra. Imágenes/guion v1.0 no aprobados: revisión pendiente de presentación.
