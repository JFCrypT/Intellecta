# CS036 v1.1 — QA teórico posterior a aprobación visual

PASS: cuatro PNG exactos. Sin música ni audio.

## Placa 1 — PASS
Fórmulas ASK/FSK/PSK y definiciones

Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Haykin, entrada de autor Communication Systems, Civilian, Encyclopedia of Physical Science and Technology (2003), §IV.B Passband Data Transmission; extracto de autor en https://www.sciencedirect.com/topics/physics-and-astronomy/pulse-code-modulation (ignorar resumen automático); Wiley confirma alcance ASK, PSK, FSK, QAM en Digital Communication Systems https://www.wileyindia.com/digital-communication-systems-an-indian-adaptation.html | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Coinciden resumen y modelo por intervalo de símbolo.

Resolución: Conservado byte a byte; PASS.

## Placa 2 — PASS
s=I+jQ, QPSK/16QAM, Gray, Es=1, tasa bruta

Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/ | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Todas las fórmulas y normalización correctas.

Resolución: Conservado byte a byte; PASS.

## Placa 3 — PASS
Estimador BER, AWGN, normalización Eb/N0

Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/ | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Correcto, redacción absoluta de comparar Eb/N0 limita otras métricas.

Resolución: Pie: «Para rendimiento BER por bit, comparar a igual Eb/N₀; no a igual Es/N₀».

## Placa 4 — PASS
ML punto cercano, QPSK teórica y 16QAM exacta Gray

MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/ | Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html

CDF por regiones 4-PAM y distancias de Hamming confirman 3Q(u)+2Q(3u)−Q(5u) sobre 4 con u=sqrt(.8γb) en 501 puntos. IC95% pass.

Resolución: Conservado byte a byte; PASS.

Sin hardware ni medición física.
