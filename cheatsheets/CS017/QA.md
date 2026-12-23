# CS017 v1.2 — GNU Octave para circuitos y control
Estado: candidata para aprobación visual del propietario. No publicar.

## Concordancia y alcance
Ejemplos originales con parámetros nuevos. Se recuperaron y cotejaron los apuntes de circuitos (unidades de primer orden, segundo orden y respuesta en frecuencia/Bode); el material de control sobre sistemas de primer y segundo orden, bloques, respuesta temporal y lugar de raíces; y el script de filtros del propietario, que utiliza `pkg load control; s = tf('s');` y `bode(H)`. Se mantiene el criterio de unidades SI en las variables de circuito y se distingue explícitamente ω en rad/s de f en Hz. No se reutilizaron imágenes, valores personales, archivos privados ni datos de la institución. El ejemplo RC emplea la convención `Vc/Vi` y el ejemplo de control relaciona la referencia R(s) con la salida C(s).

Ocho láminas:
1. Esquemático RC de primer orden, salida sobre capacitor, transferencia y configuración del paquete control.
2. Escalón de 1 V, tiempo y polo; respuesta con condiciones iniciales nulas.
3. Bode de magnitud y fase; frecuencia de corte y conversión de unidades.
4. RLC serie con salida sobre capacitor; función, polos, escalón unitario, ωn y ξ.
5. Lazo unitario negativo con K=2, función de transferencia global, comandos feedback/pole/dcgain/step.
6. Comparación de la respuesta según K=0.5, 2, 8, comando rlocus.
7. Lugar de raíces computado por Octave: ramas que parten de los polos abiertos −2 y 0, ruptura −1 a K=1, par conjugado vertical desde allí, marcadores para K=0,5; 1; 2; 8.
8. Lectura del lugar: comandos y polos, amortiguamiento, estabilidad y efecto sobre la respuesta temporal.

## Validación
- `python verificar.py`: PASS. RC analítico vs SciPy: error máximo 5,77×10⁻¹⁵. Corte fc=1,591549 Hz, ωc=10 rad/s; −3,0103 dB y −45°. 
- RLC: polos −100 ± j300 s⁻¹, ωn=316,22777 rad/s, ξ=0,31622777; contraste de respuesta con integración independiente de las ecuaciones KVL; pico muestreado 35,09 % de sobreimpulso.
- Control: ecuación característica s²+2s+K; las tres ganancias tienen polos en semiplano izquierdo. Respuestas verificadas contra EDO independiente; sobreimpulsos muestreados 0 %, 4,32 %, 30,50 %. 
- 8 imágenes 1080×1350 RGB validadas, hashes en MANIFEST_REVISION.json, y revisión visual de contacto.
- **GNU Octave nativo 9.4.0 con paquete Control 4.1.1**: ejecución headless real después de recuperar los paquetes oficiales Debian 13, comprobar SHA-256 contra el índice de distribución y extraer localmente sin privilegios ni servicios pagos. El script `verificar_octave.m` conserva las operaciones numéricas y las aserciones de `ejemplos_octave.m`, omite solo las órdenes de ventanas y gráficas y obtiene los datos del lugar de raíces con outputs. Finalizó `NATIVE_NUMERIC_QA_PASS` y exit code 0 (registro `QA_OCTAVE_NATIVE.txt`). Incluye validación de tf, pole, step, dcgain, bode, feedback y rlocus. Las curvas de las láminas están redibujadas por cálculo independiente; no se afirmaron capturas de la aplicación ni ejecución de las ventanas gráficas.

## Documentación oficial
- GNU Octave: https://docs.octave.org/latest/Using-Packages.html
- Paquete Control: https://gnu-octave.github.io/pkg-control/index.html
- tf: https://gnu-octave.github.io/pkg-control/@tf_tf.html
- step: https://gnu-octave.github.io/pkg-control/step.html
- bode: https://gnu-octave.github.io/pkg-control/bode.html
- pole: https://gnu-octave.github.io/pkg-control/@lti_pole.html
- dcgain: https://gnu-octave.github.io/pkg-control/@tf_dcgain.html
- feedback: https://gnu-octave.github.io/pkg-control/@lti_feedback.html
- rlocus: https://gnu-octave.github.io/pkg-control/rlocus.html y documentación incluida en el paquete Control 4.1.1 (verificadas).

## Revisión v1.1: ampliación de rlocus (23/12/2026)
La versión v1.1 conserva las seis primeras láminas salvo el total de páginas en el pie, y agrega láminas 07–08. `verificar_octave.m` ejecutó `[rlocus_poles,k_break]=rlocus(G,0.025,0,8)`: 320 pares de raíces nativas, ruptura K=1, sin errores. `rlocus_octave.tsv` contiene K, Re(p1), Im(p1), Re(p2), Im(p2), exportados por Octave; K se reconstruyó como −p²−2p y coincide para ambas raíces. El último par muestreado por el paquete corresponde a K≈7,97492163; el marcador final K=8 se obtuvo de `pole(feedback(8*G,1))` y se prolongó el último tramo de cada rama hasta ese marcador exacto. `verificar.py` contrastó los 320 pares con raíces del polinomio característico: error máximo 9,16×10⁻¹⁶. Verificación de polos y ξ para las cuatro ganancias seleccionadas y estado estable en K>0 (polos en semiplano izquierdo); K=0 se muestra como inicio del lugar, no como modelo cerrado estable. No se incluye sgrid por no haberse ejecutado toolkit gráfico. El gráfico es un trazado original basado en puntos nativos, no captura de pantalla. Revisión visual de ambas nuevas láminas completada. Pendiente de nueva aprobación del propietario.

## Revisión v1.2: condiciones de fase y de módulo (23/12/2026)
Por indicación del propietario, se reemplazó la deducción que encabezaba el lugar de raíces de la lámina 07 por el método usado en Teoría de Control. Referencia privada cotejada: Guía 6 — Lugar de raíces (p. 1, ejercicio 3: primero determinar pertenencia de s=−1+j, después hallar K); Ogata, capítulo 6, sección 6-2, condiciones de ángulo y magnitud. Se utiliza la misma planta original de CS017, no se reproduce la figura del material. Para realimentación negativa, K>0 y H=1: arg[G(s)H(s)]=(2m+1)180°, y |KG(s)H(s)|=1, de donde K=1/|G(s)H(s)|=|s(s+2)|. En s=−1+j, los ángulos desde los polos 0 y −2 son 135° y 45°, respectivamente; el ángulo de G es −180° (equivalente a +180° retornado por Octave), por lo que pertenece. Las distancias son √2 y √2, módulo K=2. En la ruptura s=−1, K=1; en s=−1+j√7, K=8. La lámina 08 muestra el cálculo por fase/módulo, mantiene comandos, tabla e interpretación de ξ. Se regeneraron las ocho láminas: las primeras seis conservan SHA-256 idénticos a v1.1; solo cambiaron 07 y 08. QA nativa superada en GNU Octave 9.4.0 + Control 4.1.1, y contraste independiente en los 320 pares nativos: error máximo fase unitaria 3,78×10⁻¹⁶ y módulo 1,78×10⁻¹⁵, además de verificaciones explícitas de los tres puntos. Se evita el símbolo de ángulo sin glifo mediante notación arg, equivalente. Pendiente de aprobación visual nueva; no publicar.
