# CS010 – PWM · guía técnica (versión candidata 1.3)

**Estado:** original generada por código, QA técnico y visual de preentrega; pendiente de aprobación visual del propietario. No publicada. Dos PNG 1080 × 1350 (4:5), orden 01–02, paleta y logo oficiales mediante plantilla compartida.

## Fuentes primarias verificadas
- Microchip Technology, [Pulse-Width Modulation](https://www.microchip.com/en-us/products/microcontrollers/8-bit-mcus/peripherals/waveform-control/pwm): señal digital con período y ancho activo configurables.
- Microchip Developer Help, [PWM on 8-bit PIC devices](https://developerhelp.microchip.com/xwiki/bin/view/products/mcu-mpu/8bit-pic/peripherals/ccp/pwm/): frecuencia inversa al período, media aproximada con RC.
- Microchip, [Generating Analog Signals with PWM](https://onlinedocs.microchip.com/oxy/GUID-2B17BE2C-35EB-43A9-ACC2-59322EFEA913-en-US-2/GUID-A452CD6C-0CB9-41F3-AC16-AACEBE52FF15.html): relación entre frecuencia PWM, corte del filtro y rizado.

## Comprobaciones
- Período T = Ton + Toff; f = 1/T; D = Ton/T, fracción adimensional. Si T fijo, se modifica D sin variar f.
- Dibujo programático: cada período tiene exactamente los mismos niveles y duración, ancho alto proporcional a D; primer esquema D=0,4 y dos períodos. Ejemplo de 1 kHz, T=1 ms, 25/50/75 % con VH=5 V y VL=0 V.
- Integración de señal rectangular ideal: (VH·Ton + VL·Toff)/T = D·VH + (1-D)·VL; ejecución de comprobaciones numéricas 1,25/2,50/3,75 V. No se generaliza este promedio a eficacia, potencia, tensión instantánea o respuesta de carga.
- Se explicita que PWM permanece pulsante y que el filtro puede aproximar la media, no se garantiza salida analógica perfecta.
- Inspección visual en contacto y tamaño real; sin superposición de Ton con título, fuentes visibles, reemplazo del glifo no representado “mucho mayor que” por texto legible. Se reservaron puntos centrados para productos. No se usaron imágenes de terceros ni generación artística externa.

## Reproducción
Desde `cheat-sheets-reserva/`: `python CS010/generar.py`. Los gráficos son esquemáticos y matemáticos; no se hizo una prueba física. Ver `MANIFEST_REVISION.json`.

## Revisión pedagógica v1.1
- Señal PWM como caso de modulación por duración del pulso; la información reside en la variación del ancho, no en la amplitud. Se diferencia explícitamente el ejemplo digital de la definición general de modulación por pulsos.
- Reejecución de las pruebas matemáticas y visuales: 2/2 RGB 1080×1350. Lámina 02 idéntica por SHA a la candidata anterior. La 01 queda pendiente de nueva aprobación.

## Revisión v1.2
Cotejo directo: apuntes de comunicaciones, § 4.4.1 (página impresa 19), clasifican PAM, PWM/PDM, PPM como modulación analógica por pulsos. Se usa la denominación PWM/PDM y se distingue el empleo en control digital con período fijo. Se conservan el cálculo y las hipótesis de la media de la señal ideal. Dos láminas verificadas mediante generación y control visual.

## Revisión v1.3
Notación inequívoca mediante guion bajo: t_ON, t_OFF, V_H, V_L, V_med, f_PWM y f_c. Las expresiones y valores anteriores no cambian. Nueva aprobación visual obligatoria.
