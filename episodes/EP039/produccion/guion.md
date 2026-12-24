# EP039 · Fourier y FFT
| Escena | Narración |
|---|---|
| 1 | ¿Qué frecuencias contiene una señal? La transformada de Fourier continua integra la señal multiplicada por una exponencial compleja. Con datos muestreados aplicamos la transformada discreta. |
| 2 | Sumamos dos ondas: una de ocho hercios y otra de veinticuatro, con la mitad de amplitud. En el tiempo aparecen mezcladas. |
| 3 | Tomamos doscientas cincuenta y seis muestras en un segundo. La separación entre frecuencias discretas es un hercio, y Nyquist está en ciento veintiocho. |
| 4 | La transformada discreta suma las muestras multiplicadas por exponenciales complejas. Hasta Nyquist, la frecuencia es ka por frecuencia de muestreo dividida por ene. El coeficiente tiene magnitud y fase. |
| 5 | Pero calcular cada suma directamente es costoso. La FFT de base dos separa índices pares e impares y combina resultados parciales con factores de fase. |
| 6 | La DFT directa crece cuadráticamente. La FFT crece como ene por logaritmo de ene: para grandes conjuntos, la diferencia es enorme. |
| 7 | Para obtener amplitudes unilaterales duplicamos el módulo dividido por ene, excepto en continua y Nyquist. Hallamos dos picos: ocho y veinticuatro hercios. La inversa recupera las muestras usando magnitud y fase. |
