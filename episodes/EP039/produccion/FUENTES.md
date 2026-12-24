- NumPy, Discrete Fourier Transform, convenciones y funciones: https://numpy.org/doc/stable/reference/routines.fft.html
- Cooley y Tukey, An Algorithm for Machine Calculation of Complex Fourier Series (1965), DOI 10.1090/S0025-5718-1965-0178586-1. FFT radix-2 como caso recursivo.
- Modelo propio, señal sintética discreta sin audio; dos sinusoides con frecuencias exactas de bin en 1 s. Magnitud unilateral 2|X|/N salvo DC y Nyquist.

## Revisión didáctica (24/12/2026)
- MIT OCW 12.864, capítulo 1, §1, ec. (1.1–1.4): https://ocw.mit.edu/courses/12-864-inference-from-data-and-models-spring-2005/ace73f7c12b91019a0ad145dc5313a1d_tsamsfmt_chap1.pdf . Convención de frecuencia en Hz y transformada continua con exponencial negativa; para señales absolutamente integrables. El ejemplo del video usa DFT de una ventana de muestras, no la integral ordinaria de un seno de duración infinita.
- Se aplica la DFT/FFT documentada por NumPy (convención inicial sin normalización e inversa con 1/N) para mostrar magnitudes unilaterales y recuperación del espectro complejo. https://numpy.org/doc/stable/reference/routines.fft.html
