# EP002 · Circuitos RC, RL y RLC

La pregunta del episodio: ¿por qué algunos circuitos responden con una sola dinámica y otros pueden oscilar? La versión vigente usa un escalón ideal de 5 V, estados iniciales nulos y modelos serie sin parásitos. La simulación no muestra un ensayo de laboratorio ni transcurre en tiempo real.

- **RC serie:** estado `v_C`, ecuación `RC · dv_C/dt + v_C = V_s`, energía del capacitor `C · v_C²/2`. Con `R = 2 Ω` y `C = 0,5 F`, `τ = RC = 1 s`. La respuesta es `v_C = 5 · (1 − exp(−t/τ)) V`.
- **RL serie:** estado `i_L`, ecuación `L · di_L/dt + R · i_L = V_s`, energía del inductor `L · i_L²/2`. Con `R = 2 Ω` y `L = 2 H`, `τ = L/R = 1 s` y `i_L(∞) = 2,5 A`. RC y RL alcanzan el 63,2 % de su valor final en una constante de tiempo.
- **RLC serie:** `v_C` e `i_L` son dos estados independientes en la topología mostrada; `dv_C/dt = i_L/C` y `L · di_L/dt = V_s − R · i_L − v_C`. Al eliminar `i_L`: `LC · d²v_C/dt² + RC · dv_C/dt + v_C = V_s`. Con `L = 2 H` y `C = 0,5 F`, `R_crítica = 2 · √(L/C) = 4 Ω`. Con `R = 1 Ω` hay sobrepaso y oscilación amortiguada; con `R = 6 Ω` hay una subida sin oscilación. Ambos convergen a 5 V; el intervalo dibujado no es el límite exacto.
- **Topología:** dos capacitores ideales conectados a los mismos dos nodos tienen la misma tensión; el par equivale a una sola capacitancia para esa variable. En una red general no basta contar componentes: hay que comprobar qué estados son independientes.

Las ecuaciones y las cifras se explican con modelos y dibujos propios. Referencias de teoría para [RC](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits), [RL](https://openstax.org/books/university-physics-volume-2/pages/14-4-rl-circuits), [RLC/amortiguamiento](https://openstax.org/books/university-physics-volume-2/pages/14-6-rlc-series-circuits) y [capacitores en paralelo](https://openstax.org/books/university-physics-volume-2/pages/8-2-capacitors-in-series-and-in-parallel).

Consultar el [plan y comandos de producción](produccion/LEEME.md). El guion y las escenas canónicos siguen en `produccion/`; la revisión actual es técnica, sin narración ni mezcla final y no publicable.

## Antecedente histórico: solo RC (v0.6)

### EP002 v0.6 — Carga de un capacitor en circuito RC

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
