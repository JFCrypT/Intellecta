# Intellecta — auditoría teórica independiente GPU, 27/12/2026
Estado: **PASS teórico y prueba numérica/funcional parcial; aprobación visual v1.1 pendiente.** No se afirma ejecución sobre GPU física. La revisión posterior a la aprobación sigue siendo obligatoria.

## Correcciones derivadas de la auditoría
- EP068 escena 7: se reemplazó el máximo error absoluto (métrica válida pero no equivalente al test de tolerancia) por la condición por entrada para valores finitos: |c_GPU − c_CPU| ≤ atol + rtol |c_CPU|. Se declara CPU referencia y se desactiva la aceptación de NaN.
- EP069 escenas 2 y 3: precisión de comparación FP32 sin TF32 en el ejemplo; sincronizar el stream actual, no asumir stream nulo; tiempo de pared con entradas residentes, includes lanzamiento/overhead y espera, no confundir con tiempo interno de kernel CUDA.
- EP069 escena 4: con los tiempos publicados redondeados, 16/0,3 = 53,333…; la publicación declara ≈50×. Ambos se muestran distinguidos. Escena 5: 5,8/27 = 0,214814…, CPU más rápida; backend GPU es PyTorch y NO CuPy. No son puntos de una curva homogénea.
- EP069 escena 6 y CS026 lámina 4: la suma de tiempos parciales supone fases secuenciales sin solapamiento; con transferencias y cómputo concurrentes se mide directamente el total.
- EP069 escena 7 y script reproducible: al usar assert_allclose, GPU es resultado actual y CPU referencia deseada; equal_nan=False. Script fija CUPY_TF32=0 y registra estado, precisión, tiempos de pared y ámbito de medición.
- Se conservan 18/25 imágenes byte idénticas al lote v1.0; siete modificadas. EP067 v1.0 completo permanece idéntico. EP068, EP069, CS026 pasan a v1.1, pendientes de aprobación.

## Rastro por fotograma (afirmación/expresión y fuente comprobada)
| Pieza | Escena | Cotejo |
|---|---|---|
| EP067 | 1 | CPU generalista orientada a latencia, GPU a throughput, no exclusividad. NVIDIA CUDA Programming Guide §1.2 y Best Practices Guide §2: arquitectura heterogénea. Esquema conceptual, no conteo de núcleos. |
| EP067 | 2 | c_i=a_i+b_i es suma componente a componente de vectores iguales; independencia, ejemplo [11,22,33,44]. NumPy add y Numba CUDA Kernels, modelo de hilos. |
| EP067 | 3 | Grilla → bloques → hilos, jerarquía lógica; bloque se asigna a SM. CUDA Programming Guide §1.2, §2.3. |
| EP067 | 4 | i=b_x B_x+t_x; B=4 bloque1 hilo2 ->6. Numba Writing CUDA Kernels, Thread positioning. Warp de 32 en NVIDIA, divergencia: NVIDIA §3.2 SIMT. |
| EP067 | 5 | RAM/VRAM en GPU discreta; host/dispositivo y transferencias: NVIDIA §1.2/§2.5, CuPy Basic. |
| EP067 | 6 | Decisión por paralelismo, tamaño, memoria y costo; NVIDIA Best Practices Guide y NCC Luxembourg Step 4. No afirma aceleración universal. |
| EP068 | 1 | CuPy arrays y Numba-CUDA kernels desde Python: NVIDIA §2.2, Numba-CUDA documentación de kernels. |
| EP068 | 2 | GPU/driver compatibles y comandos Linux: Numba installation (cu12) y CuPy installation (cupy-cuda12x[ctk]); ejemplo condicionado, no asumir toolkit instalado por nvidia-smi. |
| EP068 | 3 | NumPy/CuPy suma por componente; cp.asarray mueve NumPy a dispositivo, cp.asnumpy retorna al host; resultado esperado [11,22,33,44]. CuPy referencia API. |
| EP068 | 4 | Transferencia H2D/D2H explícita; asarray puede ser asíncrona y asnumpy bloqueante por defecto. Ejemplo mantiene arrays vivos sin mutaciones; stream conserva orden. |
| EP068 | 5 | @cuda.jit, cuda.grid(1) y guardia i<a.size; cada hilo escribe posición no compartida. Numba Writing CUDA Kernels, Absolute positions. Simulador oficial ejecutó el kernel exacto. |
| EP068 | 6 | G=ceil(N/B)=(N+B-1)//B (N,B positivos); 1000/256 →4 bloques, 1024 hilos y 24 fuera de rango. Numba Kernel invocation; copia explícita y device_array_like de Memory management. |
| EP068 | 7 | Para valores finitos: abs(actual-reference) ≤ atol+rtol*abs(reference), no simétrico. NumPy assert_allclose/allclose. Referencia CPU, equal_nan=False; salida simulador [0.,2.,4.,6.] y error exacto 0. |
| EP069 | 1 | C_ij=Σ A_ik B_kj, índice k=0…n−1 (convención Python). Producto 2×2 [19,22;43,50]. Algoritmo clásico n³ multiplicaciones, n²(n−1) sumas → O(n³), no afirma complejidad mínima de todos los algoritmos. MIT 18.013A §3.4; NumPy matmul. |
| EP069 | 2 | A/B iguales, FP32, CuPy TF32 deshabilitado; NumPy @ usa BLAS optimizada cuando disponible; CuPy matmul sobre dispositivo. CuPy Environment Variables CUPY_TF32, NumPy matmul, CuPy basic. |
| EP069 | 3 | perf_counter con stream actual sincronizado antes/después. Calentamiento y mediana de 7. Se mide tiempo de pared con datos residentes; CUDA events miden otra magnitud. CuPy Performance Best Practices + CUDA §2.5. |
| EP069 | 4 | Lykov et al. (2021), §III-E.1, p.6: 465×465 complex128, 16 ms NumPy CPU y 0,3 ms CuPy GPU, NVIDIA DGX-2 con V100 (CUDA 11.0). Estudio reporta 50×; cociente redondeado 53,3×. Mediciones externas, no propias. |
| EP069 | 5 | Mismo artículo: 10×10 CPU NumPy 5,8 µs, mejor GPU PyTorch 27 µs, ratio 0,2148. GPU más lenta en ese caso. Backends distintos de escena 4, no inferir curva CuPy. |
| EP069 | 6 | t_total suma tiempos H2D, cálculo, D2H, otros solo si secuencial/no solapamiento. CUDA §2.5 y NCC Luxembourg Step 4. |
| EP069 | 7 | S=mediana(t_CPU)/mediana(t_GPU); repetir n del script, validar GPU actual contra CPU referencia. NumPy assert_allclose, CuPy Performance Best Practices. Resultados dependen de entorno. |
| CS026 | 1 | Reúne jerarquía y modelo CPU/GPU, warp 32; NVIDIA §1.2, §3.2. |
| CS026 | 2 | cp.asarray, cp.asnumpy, producto matricial y vectorial; CuPy Basic, NumPy matmul. |
| CS026 | 3 | cuda.jit, cuda.grid, ceil y guardia; Numba Kernel invocation y Absolute positions. |
| CS026 | 4 | Speedup, mediana, sincronización y tiempo completo sin solapamiento; CuPy Performance Best Practices y NVIDIA §2.5. |
| CS026 | 5 | Comandos de instalación CUDA12 compatibles con documentación Numba y CuPy, driver requerido, no mezclar variantes. |

## Resultados de pruebas
- Producto 2×2 contra implementación escalar independiente; 250 productos de matrices rectangulares aleatorias FP32 pequeñas, todos exactos contra suma Python entera.
- 170 combinaciones N/B de cobertura de índices: cada posición válida se escribe una vez; ninguna fuera de rango, ceil/guardas comprobadas. Suma de vectores y ejemplo de índice exactos.
- 40 comparaciones de tolerancias manuales versus assert_allclose con valores finitos y pruebas en los límites; 40/40 concordantes.
- Matrices del benchmark n=128,512,1024,2048, CPU FP32 versus referencia CPU FP64, tolerancias declaradas satisfechas, máximo error relativo 8,59×10⁻⁷. No representa validación del backend GPU.
- Kernel exacto de ejemplo_cuda.py ejecutado por Numba-CUDA 0.30.4 / Numba 0.68.1 en **simulador CPU** con diez casos (incluye 31/32/33, 255/256/257 y 1000 con B=256), error máximo 0. Ejemplo mostrado N=1000 output [0., 2., 4., 6.], error 0. No es ejecución en GPU ni medición de rendimiento.
- Script benchmark CPU-only ejecutado; ambas rutas GPU quedan condicionadas a CUDA físico disponible. Compilación sintáctica de los dos scripts PASS.
- El 2021 QTensor paper cita tiempos de operación, no una medición propia de flujo completo incluidas todas transferencias; se mantiene esta distinción en guion, pantallas y documentación.

## Fuentes verificadas
1. NVIDIA CUDA Programming Guide: https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html ; https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/writing-cuda-kernels.html ; https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/asynchronous-execution.html ; https://docs.nvidia.com/cuda/cuda-programming-guide/03-advanced/advanced-kernel-programming.html .
2. NVIDIA CUDA C++ Best Practices Guide: https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html (arquitectura y optimización).
3. Numba-CUDA Installation, Writing CUDA Kernels, Memory Management y Simulator: https://nvidia.github.io/numba-cuda/user/installation.html ; https://nvidia.github.io/numba-cuda/user/kernels.html ; https://nvidia.github.io/numba-cuda/user/memory.html ; https://nvidia.github.io/numba-cuda/user/simulator.html .
4. CuPy Installation, Basic, asarray/asnumpy, performance, environment: https://docs.cupy.dev/en/stable/install.html ; https://docs.cupy.dev/en/stable/user_guide/basic.html ; https://docs.cupy.dev/en/stable/reference/generated/cupy.asarray.html ; https://docs.cupy.dev/en/stable/reference/generated/cupy.asnumpy.html ; https://docs.cupy.dev/en/stable/user_guide/performance.html ; https://docs.cupy.dev/en/stable/reference/environment.html .
5. NumPy matmul y assert_allclose/allclose: https://numpy.org/doc/stable/reference/generated/numpy.matmul.html ; https://numpy.org/doc/stable/reference/generated/numpy.testing.assert_allclose.html ; https://numpy.org/doc/stable/reference/generated/numpy.allclose.html .
6. MIT OpenCourseWare 18.013A, Calculus with Applications, §3.4 Matrix Multiplication: https://ocw.mit.edu/ans7870/18/18.013a/textbook/HTML/chapter03/section04.html ; MIT 6.172 lecture 8, square matrix multiplication: https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/5655e50541f85421cc47b7c85d8e5de3_MIT6_172F18_lec8.pdf#page=32 .
7. University of Luxembourg NCC, Practical, Steps 3–4: https://uniluxembourg.gitlab.io/hpc/ncc-luxembourg/Trainings/courses/python-gpu-acceleration/practical/ .
8. D. Lykov et al., *Performance Evaluation and Acceleration of the QTensor Quantum Circuit Simulator on GPUs*, 2021, §§II-E.1 y III-E.1, Table III, p.6: https://web.ece.ucsb.edu/~zhengzhang/conf/2021_SC_GPU_QTensor.pdf#page=6 .
