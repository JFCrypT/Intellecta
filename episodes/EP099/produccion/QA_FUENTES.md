# EP099 v1.1 — cotejo teórico posterior a aprobación visual

PASS teórico y visual exacto; no equivale a QA audiovisual.

## Escena 1 — PASS
Afirmación: BER experimental bits erróneos/total; 25/10000=.0025=.25%

Fuente: MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/ | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Aritmética y etiquetas correctas.

Resolución: Conservado byte a byte; PASS.

Límite: Ejemplo didáctico ideal.

## Escena 2 — PASS
Afirmación: r=s+n, nI,nQ iid N(0,N0/2)

Fuente: Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/

Evidencia: Modelo normalización complejo coherente; nube recibida ejemplo sintetizado.

Resolución: Conservado byte a byte; PASS.

Límite: Blanco y Gaussiano, no canal real; muestra a instante de decisión.

## Escena 3 — PASS
Afirmación: Es=1,k=log₂M,Eb=1/k,N0=1/(kγb)

Fuente: Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/

Evidencia: Correcto. Igual Eb/N0 exige N0 distinto si Es=1. Título afirma igual energía de bit cuando Eb diferentes; ᵦ aparece como glifo ausente en tres ubicaciones.

Resolución: Título «Comparación a igual E_b/N₀» o «Igual relación energía de bit / ruido». Cajas E_s=1; E_b=0,5 y E_b=0,25; pie «A igual E_b/N₀: N₀ cambia con k». Usar ASCII o mathtext. Aplicación «Para comparar rendimiento por bit, fijá Eb/N₀, no Es/N₀».

Límite: Comparar igual Es/N0 puede ser válido para otro objetivo de investigación.

## Escena 4 — PASS
Afirmación: Detección por mínima distancia y simulación Monte Carlo

Fuente: Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/

Evidencia: Código correcto con c,labels,k,N,db,rng predefinidos; semilla fija en render.py pero no panel.

Resolución: Rotular «Fragmento: c normalizada, labels=Gray; rng=default_rng(20261227)» o proveer código completo enlazado.

Límite: ML equivale a MAP con símbolos equiprobables; sincronía perfecta.

## Escena 5 — PASS
Afirmación: QPSK Q(√(2γb)); BER Monte Carlo QPSK vs 16QAM 0–8dB

Fuente: Gallager MIT 6.450 lecturas 14–15 WGN y detección AWGN, https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ ; MathWorks fórmulas BER (M); Proakis/Salehi 5ª, cap.3 Digital Modulation Schemes y cap.4 Optimum Receivers for AWGN Channels identificados en índice editorial https://glencoe.mheducation.com/sites/0072957166/information_center_view0/table_of_contents.html ; Carlson/Crilly 5ª, caps.9,14,16 confirmados en índice oficial https://www.mheducation.com/highered/product/communication-systems-carlson.html | MathWorks, Analytical Expressions Used in berawgn, §M-PSK, §M-PAM, §M-QAM https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html ; notación https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html ; Cho/Yoon (2002) exact Gray PAM/QAM, IEEE Trans Commun 50(7), DOI 10.1109/TCOMM.2002.800818 https://ieeexplore.ieee.org/document/1021039/

Evidencia: 501 γ por esquema, comparación exacta por CDF independiente PASS. Nuevo MC semilla 834199, 10/10 teoría en IC95%, z max 1,066; 6dB 0,0023525 vs 0,0278175. Visual original 6dB 0,00248 vs 0,02800 coincide QA original.

Resolución: Conservado byte a byte; PASS.

Límite: Sólo cinco puntos simulados con líneas guía; no equivalencia universal ni hardware.

Prueba independiente reproducida; no ensayos físicos. Material de estudio cotejado en comunicaciones, sin mención institucional pública. No se consultó texto íntegro de libros cerrados.
