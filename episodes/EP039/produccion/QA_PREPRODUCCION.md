- DFT matricial directa y FFT radix-2 propia comparadas con FFT NumPy y siete tamaños 2^k; error máximo del ejemplo vs NumPy 3,3011e-14. IFFT recupera señal, tolerancia 1e-12. Dos picos normalizados en 8 Hz (1) y 24 Hz (0,5), resto <1e-12. No confundir FFT con transformada diferente.
- N=256, fs=256 Hz, 1 s; resolución 1 Hz y Nyquist 128 Hz. Gráfico de magnitud unilateral, fase necesaria para IFFT. N²=65536 y N log₂N=2048 son escalas indicativas, no conteos exactos ni latencia.
- 7/7 PNG 1080x1920, reproducción exacta y movimiento comprobado. Ver guion, SRT y cues regenerados; índice k y frecuencia fₖ=k·fₛ/N explícitos.. Pendiente aprobación, sin voz.

## Revisión didáctica (pendiente nueva aprobación)
- Se incorpora integral continua, hipótesis de integrabilidad, señal y evaluación numérica, DFT con límites de sumación, bin de frecuencia del semiespectro positivo, aplicación con np.fft.fft, FFT radix-2, comparación asintótica, normalización de magnitudes e inversa. Se incorpora la definición continua y explicación de la magnitud unilateral a guion/cues/SRT; los nuevos tiempos son provisionales, no ASR.
- MathText analizó 7/7 fórmulas del manifiesto didáctico; model.py ejecutado nuevamente, error FFT vs NumPy 3,3011e-14.

- Auditoría v3: DFT/FFT PASS, error 3,3011043020264055e-14 frente a NumPy. Se hizo explícita la equivalencia radianes/segundo a Hz, ambas salidas de la mariposa radix-2, y la hipótesis real/N par para normalizar la amplitud unilateral. Las gráficas, ejemplo de 256 muestras y dos frecuencias, e IFFT permanecen consistentes.
