# EP002 — Carga de un capacitor en circuito RC

## Modelo científico

Circuito ideal serie, capacitor inicialmente descargado, escalón de 5 V, R=1 kΩ, C=1000 µF. Se desprecia resistencia interna de la fuente, pérdidas del capacitor y otros parásitos.

- Ley de Kirchhoff: V = R i + Vc, con i = C dVc/dt.
- Solución: Vc(t) = V (1 - exp(-t/(RC))).
- Corriente: i(t) = (V/R) exp(-t/(RC)).
- τ = RC = 1 s; Vc(τ)/V ≈ 0,63212 y Vc(5τ)/V ≈ 0,99326.
- Para 2R y la misma C, τ se duplica; la respuesta es más lenta en el tiempo físico. El eje se normaliza con la constante del circuito de referencia R, no con la constante propia de cada curva.

La corriente convencional animada circula por los conductores; las placas se representan separadas, con carga de signos opuestos. Se usa una escala temporal didáctica, no se afirma que la simulación avance en tiempo real. Las cifras redondeadas de tensión, corriente y porcentaje se calculan a partir del modelo.

Referencia: [OpenStax University Physics Vol. 2, 10.5 RC Circuits](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits), consultada el 21/12/2026. Guion y animación originales de Intellecta.

## Evidencias y estado

`subtitles/guion.srt` contiene el guion expresado como ocho bloques; no corresponde a los tiempos definitivos de audio. El montaje genera subtítulos sincronizados con cada toma. El modelo se encuentra en `src/produccion/temas/rc.py`.

La narración masculina se sintetiza experimentalmente sin clonación. Se exige revisión perceptiva del acento y pronunciación, licencia y umbral visual; no se autoriza publicación.

El primer montaje documentado dura 29,57 s y contiene 887 fotogramas. Los controles técnicos pasan; la coincidencia ASR estricta no pasa (2/80 ediciones), por lo que permanece en cuarentena. Las evidencias detalladas están en `versiones/v0.6/`.
