# CS006 — PID y Ziegler–Nichols · revisión privada v1

**Estado:** candidato técnicamente comprobado, pendiente de aprobación visual de José. 3 láminas PNG, 1080 × 1350 RGB (4:5). No publicación ni medios en Git.

## Contenido y verificación
1. Diagrama de realimentación unitaria negativa; error e = r − y; forma paralela e ideal. Equivalencias Ki = Kp/Ti, Kd = Kp·Td y unidades coherentes al expresar el tiempo en segundos. Límites prácticos de saturación, anti-windup, derivada filtrada.
2. Método 1 (reacción en lazo abierto): G1(s)=1/(s+1)^3, y(t)=1−exp(−t)(1+t+t²/2). Se calculó la tangente en t=2 a pendiente 2 exp(−2); intersecciones L=0,8054719505 s y L+T=4,5 s; T=3,6945280495 s. Para ganancia estática unitaria se aplican P/PI/PID de Ogata 5.ª ed. Tabla 8-1: Kp de T/L, 0,9T/L y 1,2T/L respectivamente. PID: Ti=2L, Td=0,5L => Kp=5,5041440691; Ti=1,6109439011 s; Td=0,4027359753 s; Ki=3,4167198904 s⁻¹; Kd=2,2167168297 s. Dibujado con curva analítica, no copiado.
3. Método 2 (ganancia última en lazo cerrado): planta independiente G2=6/[(s+1)(s+2)(s+3)]. Bajo P, característica s³+6s²+11s+6(1+Kp). Ku=10 por Routh: 66=6(1+Ku), raíces −6 y ±j√11. El ensayo Kp=6 es amortiguado; Kp=10 sostenido. I y D anuladas durante ensayo. Período analítico Tu=2π/√11≈1,89445165 s. Con muestreo simulado de 5 ms los cinco picos EP030 son índices 599, 978, 1357, 1735, 2114; Tu=(2114−599)·0,005/4=1,89375 s. Reglas Ogata Tabla 8-2: 0,6Ku, Tu/2, Tu/8; Kp=6; Ti=0,946875 s; Td=0,23671875 s; Ki=6,3366336634 s⁻¹; Kd=1,4203125 s. No confundir Ku/Tu de ensayo con las ganancias del PID. Se explicita que son variables normalizadas y métodos no universales; no se provocan oscilaciones físicas ni se afirma la estabilidad final.
4. El test independiente contrasta las curvas calculadas contra scipy.signal.step para las dos funciones de transferencia; tangencia e intersecciones, conversiones, raíces, picos y datos de EP030. Resultado local: PASS (véase test).
5. Revisión visual a tamaño completo: títulos, tablas, leyendas, curva, línea de tangencia y puntos de intersección, intervalo Tu, nombres de parámetros; ajustes para quitar solapamientos. No aparecen cajas de caracteres Unicode ni se usa punto centrado como separador de etiquetas. Identidad compartida.

## Referencias
- J. G. Ziegler y N. B. Nichols, «Optimum Settings for Automatic Controllers», Transactions ASME 64, 1942. [Original digitalizado en servidor universitario USN](https://web01.usn.no/~davidr/iia1117/control/theory/papers/Ziegler_Nichols_%201942.pdf); [DOI](https://doi.org/10.1115/1.4019264). Se contrastó el original, que diferencia ambas vías de identificación.
- K. Ogata, *Ingeniería de control moderna*, 5.ª ed., sec. 8-2, pp. 569–571, tablas 8-1/8-2. Referencia canónica de EP030; las reglas se corroboraron en la [reproducción académica de UCSB de las tablas equivalentes 10-4 y 10-5 de Ogata](https://courses.ece.ucsb.edu/ECE179/179D_F12Byl/pdf/Lecture6_PID_2.pdf#page=3).
- [Guion técnico de EP030 en Intellecta](https://github.com/JFCrypT/Intellecta/blob/main/episodes/EP030/produccion/guion.md), ejemplos verificados y fuentes. Los datos simulados se reutilizan, no se divulga firmware ni datos privados de un proyecto de José. No se copiaron gráficos ni diagramas.

## Reproducibilidad
Desde la raíz del lote (cheat-sheets-reserva), `python CS006/generar.py` y `python CS006/test_cs006.py`. Requiere Python, Pillow, NumPy (render), SciPy (test); usa style.py y recursos visuales locales del proyecto. MANIFEST.json identifica cada producto y fuente. Los PNG quedan en reserva privada.
