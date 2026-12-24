# EP039 · Fourier y FFT
| Escena | Narración |
|---|---|
| 1 | Una señal puede parecer complicada, pero ¿qué frecuencias contiene? Fourier permite representarla mediante componentes sinusoidales. Veamos un ejemplo. |
| 2 | Sumamos dos ondas: una de ocho hercios y otra de veinticuatro, con la mitad de amplitud. En el tiempo aparecen mezcladas. |
| 3 | Tomamos doscientas cincuenta y seis muestras en un segundo. La separación entre frecuencias discretas es un hercio, y Nyquist está en ciento veintiocho. |
| 4 | La transformada discreta compara las muestras con exponenciales complejas. Cada índice corresponde a una frecuencia: ka por frecuencia de muestreo, dividida por ene. La suma da magnitud y fase. |
| 5 | Pero calcular cada suma directamente es costoso. La FFT de base dos separa índices pares e impares y combina resultados parciales con factores de fase. |
| 6 | La DFT directa crece cuadráticamente. La FFT crece como ene por logaritmo de ene: para grandes conjuntos, la diferencia es enorme. |
| 7 | Encontramos dos picos, exactamente ocho y veinticuatro hercios. La transformada inversa recupera la señal. Así podemos analizar vibraciones, comunicaciones y mediciones. |
