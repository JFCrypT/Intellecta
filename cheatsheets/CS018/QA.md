# CS018 v1.0 — Scilab aplicado a circuitos y sistemas de control

**Estado:** 6 imágenes originales RGB de 1080×1350, listas para presentación privada; pendiente aprobación visual expresa de esta versión. No se publicaron.

## Concordancia académica y alcance

- Material de estudio de Teoría de Circuitos, unidades 1, 2 y 12: constante de tiempo y escalón de circuito RC, circuito RLC serie, parámetros de segundo orden, análisis de frecuencia y Bode. Se adoptan las expresiones y nomenclatura de control estudiadas (C(s)/R(s), ξ, ωn, polos, lazo de realimentación negativa).
- Teoría de Control: respuesta temporal, guía de diagramas de bloques y formulario. Todos los valores, ejemplos, gráficas y diagramas son originales; no se reprodujo material privado de la institución. No se afirma que estos comandos de Scilab hayan sido exigidos por la cátedra.
- Las láminas se pueden seguir acumulativamente en SciNotes. Se aporta `ejemplos.sce` con todos los comandos, etiquetas de ejes y gráficos. No requiere módulos de ATOMS: `syslin`, `csim`, `bode`, `roots` y la realimentación `/.` son funciones nativas de Scilab. Se incluyen comandos de control continuo, no de simulación de conmutación no lineal ni de circuitos en Xcos.

## Contenido y comprobaciones

1. RC serie, salida en C, R=1000 Ω y C=100 µF: H(s)=1/(0,1s+1), τ=0,1 s.
2. Escalón unitario de 1 V, estado inicial nulo: vC(t)=1−exp(−t/τ); t=τ alcanza el 63,2121 %, t=5τ alcanza el 99,3262 %.
3. Bode: f en Hz, ω=2πf; fc=1,591549 Hz, ωc=10 rad/s, en el corte −3,0103 dB y −45°. Asintótico de −20 dB/década a altas frecuencias. No confundir la interfaz Bode de Scilab (Hz por defecto) con la de GNU Octave (rad/s).
4. RLC serie, salida en C, R=20 Ω, L=0,1 H, C=100 µF: H(s)=1/(10⁻⁵s²+0,002s+1), polos −100±j300 s⁻¹, ωn=316,228 rad/s, ξ=0,316228 y ωd=300 rad/s; máximo 1,35092 V para un escalón de 1 V a t=10,472 ms. La simulación se calcula en segundos y la lámina muestra el eje en milisegundos.
5. G(s)=1/[s(s+2)], K=2 con H(s)=1 y realimentación negativa: T(s)=2/(s²+2s+2), polos −1±j s⁻¹. Se comprueba contra la expresión temporal analítica.
6. Comparación K=0,5,2,8 con la misma planta; aquí ξ=1/√K, las tres ganancias producen polos estables y al incrementar K surge mayor sobreimpulso. No extrapolar a sistemas arbitrarios.

## Ejecución y revisión

- `python generar.py`: 11 contrastes independientes con NumPy/SciPy y expresión analítica, identificación de polos, pico y magnitud/fase del Bode; PASS. Se comprobaron dimensiones y modo RGB y decodificación de los 6 PNG. `MANIFEST_REVISION.json` contiene los SHA256, tamaños y versión exactos.
- **Scilab nativo real:** binario oficial libre 6.1.0.1582621796 en entorno GNU/Linux, ejecutado sin modificar el sistema. Se utilizaron librerías compatibles locales en directorio temporal. `scilab-cli -nb -f verificar.sce` finalizó con código 0 y mensaje **CS018 PASS**. Diez aserciones nativas: respuesta RC, evaluación compleja con repfreq, parte real e imaginaria de los polos RLC, escalón RLC, parte real e imaginaria de los polos de control, escalón de control, dimensiones del barrido y coincidencia de la curva K=2. No es una prueba física de circuitos.
- Las llamadas a gráficos y SciNotes se verificaron por su documentación oficial; el entorno no cuenta con servidor gráfico, por lo que no se afirma haber ejecutado los comandos gráficos. Los trazados publicados son recreaciones originales con los mismos sistemas, comprobadas independientemente; no se presentan como capturas de Scilab.
- Se inspeccionaron las seis láminas, circuitos, diagramas de bloques, leyendas, orden de magnitud, unidades y código. No se usan credenciales ni libros o apuntes privados como recursos públicos.

## Referencias oficiales de comandos

- [syslin](https://help.scilab.org/docs/6.1.0/en_US/syslin.html)
- [csim](https://help.scilab.org/csim.html)
- [bode](https://help.scilab.org/docs/6.1.0/en_US/bode.html): frecuencia de entrada y salida usual en Hz.
- [repfreq](https://help.scilab.org/docs/2026.1.0/en_US/repfreq.html)
- [feedback (operador /.)](https://help.scilab.org/doc/6.1.1/en_US/feedback.html)
- [plot](https://help.scilab.org/docs/6.1.0/en_US/plot.html)
- [Scilab 6.1.0, distribución oficial](https://www.scilab.org/download/scilab-6.1.0).

## Descripción candidata

De un circuito a su modelo matemático, y del modelo a su respuesta.

Con Scilab podés analizar un RC y un RLC, obtener sus polos, graficar Bode y comparar sistemas de lazo cerrado. En estas seis láminas vas a encontrar código y ejemplos para seguir paso a paso.

Guardá esta guía para tu próximo ejercicio.

#Intellecta #Scilab #Circuitos #SistemasDeControl #IngenieríaElectrónica
