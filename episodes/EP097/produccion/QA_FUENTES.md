# EP097 v1.1 — cotejo teórico posterior a aprobación visual

PASS teórico y visual exacto; no equivale a QA audiovisual.

## Escena 1 — PASS
Afirmación: Modulación de portadora por datos; ASK/FSK/PSK

Fuente: Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Haykin, entrada de autor Communication Systems, Civilian, Encyclopedia of Physical Science and Technology (2003), §IV.B Passband Data Transmission; extracto de autor en https://www.sciencedirect.com/topics/physics-and-astronomy/pulse-code-modulation (ignorar resumen automático); Wiley confirma alcance ASK, PSK, FSK, QAM en Digital Communication Systems https://www.wileyindia.com/digital-communication-systems-an-indian-adaptation.html | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Definición y expresión correctas; gráfico serial MODULADORA→PORTADORA→MODULACIÓN/CANAL fusiona bloques e implica que datos generan portadora.

Resolución: Dos entradas paralelas «MODULADORA (bits)» y «PORTADORA local» al bloque «MODULADOR: señal modulada», luego flecha a CANAL y RECEPCIÓN.

Límite: Modelo passband básico.

## Escena 2 — PASS
Afirmación: ASK asigna amplitud, OOK A0=0,A1=A

Fuente: Haykin, entrada de autor Communication Systems, Civilian, Encyclopedia of Physical Science and Technology (2003), §IV.B Passband Data Transmission; extracto de autor en https://www.sciencedirect.com/topics/physics-and-astronomy/pulse-code-modulation (ignorar resumen automático); Wiley confirma alcance ASK, PSK, FSK, QAM en Digital Communication Systems https://www.wileyindia.com/digital-communication-systems-an-indian-adaptation.html | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Bits 1011, onda 4 kHz por 1 ms, ausencia en 0; gráfico correcto.

Resolución: Conservado byte a byte; PASS.

Límite: Ejemplo ideal rectangular.

## Escena 3 — PASS
Afirmación: FSK asigna frecuencia, BFSK 2/4kHz amplitud fija

Fuente: Haykin, entrada de autor Communication Systems, Civilian, Encyclopedia of Physical Science and Technology (2003), §IV.B Passband Data Transmission; extracto de autor en https://www.sciencedirect.com/topics/physics-and-astronomy/pulse-code-modulation (ignorar resumen automático); Wiley confirma alcance ASK, PSK, FSK, QAM en Digital Communication Systems https://www.wileyindia.com/digital-communication-systems-an-indian-adaptation.html | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Cuatro o dos ciclos/ms, gráfico correcto; fórmula por intervalo símbolo y fase elegida.

Resolución: Añadir «durante cada intervalo Ts» en voz; fase según implementación; este ejemplo continuidad por ciclos enteros.

Límite: No confundir FSK general con CPFSK.

## Escena 4 — PASS
Afirmación: BPSK fase 0 o π según bit, A constante

Fuente: Haykin, entrada de autor Communication Systems, Civilian, Encyclopedia of Physical Science and Technology (2003), §IV.B Passband Data Transmission; extracto de autor en https://www.sciencedirect.com/topics/physics-and-astronomy/pulse-code-modulation (ignorar resumen automático); Wiley confirma alcance ASK, PSK, FSK, QAM en Digital Communication Systems https://www.wileyindia.com/digital-communication-systems-an-indian-adaptation.html | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Visual correcto, fase π para 1 y 0 para 0; convención explícita.

Resolución: Conservado byte a byte; PASS.

Límite: Modelo sin filtro, amplitud ideal.

## Escena 5 — PASS
Afirmación: Demodulación estima símbolo y recupera bit

Fuente: Robert Gallager, MIT 6.450, cap.6 §6.1–6.5 (Fig.6.1, Eq.6.2, constelaciones 2^b, QAM, baseband/passband) https://ocw.mit.edu/courses/6-450-principles-of-digital-communications-i-fall-2006/1e8d60eb6c0a68cc48e81af039fd4af6_book_6.pdf ; apuntes de autor https://ocw.mit.edu/courses/6-450-principles-of-digital-communication-i-fall-2009/pages/lecture-notes/ | Haykin, entrada de autor Communication Systems, Civilian, Encyclopedia of Physical Science and Technology (2003), §IV.B Passband Data Transmission; extracto de autor en https://www.sciencedirect.com/topics/physics-and-astronomy/pulse-code-modulation (ignorar resumen automático); Wiley confirma alcance ASK, PSK, FSK, QAM en Digital Communication Systems https://www.wileyindia.com/digital-communication-systems-an-indian-adaptation.html | Material privado de estudio del usuario, resumen_siscom1(2).pdf, 43 páginas, SHA256 2960564cf3603ddd7f9142285acdf823c1c69535036b7e6afe7271b6be3c7199; pp. PDF 10, 15–16, 19, 41–42 (impresas 9,14–15,18,40–41): §2.1.1, §3.2–3.4, §4.1–4.2.3, §8.5–8.5.3. Leído directamente; ninguna placa o salida pública debe mencionar institución.

Evidencia: Fórmula y frase correctas; mismo diagrama serial causal erróneo de escena 1.

Resolución: Diagrama moduladora + portadora→modulador→canal→demodulador/decisión→bits estimados.

Límite: Error depende de canal y distancia para representación apropiada.

Prueba independiente reproducida; no ensayos físicos. Material de estudio cotejado en comunicaciones, sin mención institucional pública. No se consultó texto íntegro de libros cerrados.
