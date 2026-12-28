# EP098 v1.1 — cotejo teórico posterior a aprobación visual

PASS teórico y visual exacto; no equivale a QA audiovisual.

## Escena 1 — PASS
Afirmación: s=I+jQ; coordenadas en fase y cuadratura

Fuente: Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html

Evidencia: Punto 3+j2 dibujado consistente.

Resolución: Conservado byte a byte; PASS.

Límite: Representación de símbolo, no señal física compleja.

## Escena 2 — PASS
Afirmación: QPSK cuatro fases y 2 bits/símbolo; normalización, Gray

Fuente: Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/ | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Puntos ±1±j /√2, Es=1; Hamming 1 entre vecinos; cálculo independiente.

Resolución: Conservado byte a byte; PASS.

Límite: Ejemplo didáctico ideal.

## Escena 3 — PASS
Afirmación: 16-QAM cuadrada, ±1 ±3/√10 y Gray por eje

Fuente: Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/ | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Es=2×mean([9,1,1,9])/10=1, Gray 00,01,11,10; gráfica correcta.

Resolución: Conservado byte a byte; PASS.

Límite: Ejemplo didáctico ideal.

## Escena 4 — PASS
Afirmación: Rb=Rs log2M; 1Mbaud→2 y 4Mbit/s sin sobrecarga

Fuente: Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: 2^k=M. Equivalente a VT=(1/T) log₂n en resumen, bruto no útil.

Resolución: Conservado byte a byte; PASS.

Límite: Mapeo fijo; equiprobabilidad es suficiente, no necesaria para tasa bruta.

## Escena 5 — PASS
Afirmación: dmin QPSK √2, 16QAM 2/√10 a igual Es

Fuente: Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/ | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Verificación por separación horizontal/vertical; 1,414 y 0,632; límites de ancho banda claros.

Resolución: Conservado byte a byte; PASS.

Límite: Ejemplo didáctico ideal.

Prueba independiente reproducida; no ensayos físicos. Material de estudio cotejado en comunicaciones, sin mención institucional pública. No se consultó texto íntegro de libros cerrados.
