# GPU — comprobación teórica posterior a la aprobación del 27/12/2026

**Veredicto:** PASS teórico y funcional parcial, con limitación explícita: no se ejecutó el programa en una GPU física propia. QA audiovisual final pendiente. Aprobación expresa 17:07 AR, «Aprobar ciclo corregido». Versiones definitivas de preproducción: EP067 v1.0, EP068 v1.1, EP069 v1.1, CS026 v1.1; no utilizar EP068/069/CS026 v1.0. Sin modificaciones visuales posteriores a la aprobación.

ZIP aprobado verificado, SHA-256 `2adccd089bcfe0af3dfd2c1c06d063db60d4f1101de36357d030a8114db9700f`. Las 25 imágenes extraídas, sus manifiestos por pieza y su regeneración independiente coinciden byte a byte; ambos scripts de ejemplo coinciden con los entregados. Este control se realiza después del visto bueno, no reutiliza como sustituto la revisión previa.

## Cotejo consciente de cada escena y lámina

Se releen los guiones y el código de la versión aprobada junto a las fuentes primarias. Se conserva la [auditoría previa](REVISION_TEORICA_GPU_v1.1.md) (tabla de fuentes ampliada); el presente informe registra la comprobación posterior.

| Pieza/escena | Cotejo específico después de la aprobación | Resultado |
|---|---|---|
| EP067 1 | NVIDIA §1.2.1 arquitectura heterogénea y §1.2.2: CPU y GPU pueden ejecutar en paralelo, se distinguen prioridades de diseño, no exclusividad. | PASS |
| EP067 2 | Suma componente a componente de vectores de igual dimensión: [1,2,3,4]+[10,20,30,40]=[11,22,33,44]. Cada entrada independiente. | PASS |
| EP067 3 | NVIDIA §1.2 y Numba Writing CUDA Kernels: grilla, bloques, hilos; modelo lógico de distribución de bloques a SM, no conteo de recursos físicos. | PASS |
| EP067 4 | Índice global unidimensional = índice de bloque × dimensión del bloque + índice local; 1×4+2=6. Warp 32 hilos y divergencia, guía CUDA SIMT. | PASS |
| EP067 5 | NVIDIA §1.2.1 host/device; CuPy asarray/asnumpy. RAM y VRAM en GPU discreta, no se afirma separación física universal. | PASS |
| EP067 6 | NVIDIA Best Practices: tasa de procesamiento y costo de mover datos; no aceleración universal. | PASS |
| EP068 1 | CuPy arrays y Numba jit, código Python para GPU; requisito de entorno NVIDIA compatible. | PASS |
| EP068 2 | CuPy Installation (PyPI CUDA 12 y extra ctk) y Numba CUDA Installation (extra cu12): ambos comandos válidos, condicionados a driver/versión compatible. nvidia-smi no prueba por sí solo disponibilidad de toolkit. | PASS |
| EP068 3 | cp.asarray sobre arrays NumPy y suma; cp.asnumpy recupera salida. Resultado exacto esperado [11,22,33,44]. No ejecución CuPy física local. | PASS |
| EP068 4 | asarray puede encolar H2D asíncrono; asnumpy es bloqueante por defecto. El ejemplo conserva entradas y no las modifica; las operaciones siguen orden de stream. | PASS |
| EP068 5 | Numba Writing CUDA Kernels, Absolute positions: cuda.grid(1) y guardia i<a.size válidos para arrays iguales. No acceso fuera de rango, escritura individual. | PASS |
| EP068 6 | Numba Kernel invocation: (N+B−1)//B para positivos equivale a ceil(N/B); 1000/256 → 4 bloques, 1024 hilos, 24 descartados. | PASS |
| EP068 7 | NumPy assert_allclose: referencia CPU como segundo argumento, magnitudes finitas, tolerancias 1e-5/1e-6, equal_nan=False. Kernel exacto simulado: salida [0.,2.,4.,6.], error 0. | PASS |
| EP069 1 | MIT 18.013A §3.4 y NumPy matmul; C_ij=Σ A_ik B_kj, resultado 2×2 [[19,22],[43,50]], n³ productos y n²(n−1) sumas para algoritmo clásico; no límite inferior de todos los algoritmos. | PASS |
| EP069 2 | CuPy Environment CUPY_TF32=0 antes del import; NumPy/CuPy reciben matrices del mismo tipo FP32 y valores. Distinto del artículo complex128; no equiparar rendimientos. | PASS |
| EP069 3 | CuPy Performance Best Practices: lanzamiento asíncrono; cronómetro de host correcto para tiempo de pared al sincronizar el stream antes y después. En ejemplo se toma stream actual; script selecciona null explícitamente. Calentamiento y mediana 7. | PASS |
| EP069 4 | Lykov et al. 2021 p.6 §III-E.1: dos matrices complex128 de tamaño 465, 16 ms CPU NumPy, 0,3 ms GPU, rendimiento CuPy 2,38 TFLOP/s. Hardware DGX-2 V100; cociente de tiempos aproximados 160/3≈53,3; autores ≈50×. No medición propia ni tiempo de flujo total. | PASS |
| EP069 5 | Misma fuente: 10×10, NumPy CPU 5,8 μs, mejor backend GPU PyTorch 27 μs; S=29/135≈0,215. CPU ≈4,66× más rápida en esa comparación. Distinto backend; no curva homogénea de CuPy. | PASS |
| EP069 6 | CUDA §2.5 sobre concurrencia y CuPy cronometraje: suma de etapas únicamente sin solapamiento; si concurrentes, medir directamente el tiempo de pared total. | PASS |
| EP069 7 | S=mediana(t_CPU)/mediana(t_GPU), ambas magnitudes positivas y mismas unidades; valida resultado GPU actual contra CPU referencia. El script mide por separado datos residentes y flujo completo. CPU-only no emite campos ni aceleración GPU. | PASS |
| CS026 1 | NVIDIA §1.2 y §3.2: jerarquía lógica y warp 32, descripción no exclusiva de CPU/GPU. | PASS |
| CS026 2 | CuPy asarray/asnumpy y operación NumPy/CuPy equivalente; condición de memoria y orden de ejecución. | PASS |
| CS026 3 | Numba grid(1), lanzamiento y guarda, cálculo exacto de índice y cobertura. | PASS |
| CS026 4 | Speedup y tiempos sincronizados; suma de tiempos parciales exige no solapamiento. | PASS |
| CS026 5 | CuPy/Numba instrucciones de instalación CUDA 12, driver compatible, no mezclar variantes. | PASS |

## Evidencias numéricas posteriores

- [QA numérica](QA_GPU_NUMERICA_POST.json): 250 productos rectangulares FP32 contra referencia escalar, 170 geometrías de grilla, 40 comparaciones asimétricas de tolerancia, n=128/512/1024/2048 FP32 vs FP64 error relativo máximo 8,59×10⁻⁷.
- [QA adicional](QA_GPU_ADICIONAL_POST.json), script reproducible `scripts/qa_gpu_post_adicional.py`: nuevos 120 productos complex128 independientes, 200 casos aleatorios de límites de grilla; cálculo racional exacto de los dos cocientes. 370 productos y 370 combinaciones de geometría/bordes en total.
- [QA simulador](QA_GPU_CUDASIM_POST.json): Numba-CUDA 0.30.4 / Numba 0.68.1, 10 combinaciones de tamaño/bloque, más ejemplo N=1000: error 0. Corrobora semántica del kernel en simulación, no compilación ni rendimiento físico.
- [QA CPU-only](QA_GPU_CPU_ONLY_POST.json): script exacto ejecutado con cuatro tamaños, siete repeticiones por cada uno y calentamiento; no se compara con cifras GPU de otra máquina. No se detectó dispositivo NVIDIA para ejecución física.
- No inferir una aceleración concreta del script de ejemplo sin ejecutar en hardware real. EP069 muestra datos experimentales externos, atribuidos al artículo.

## Fuentes consultadas de nuevo

1. [NVIDIA CUDA Programming Guide §1.2](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html), y [§2.5](https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/asynchronous-execution.html), [Best Practices](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html).
2. [Numba-CUDA: kernels](https://nvidia.github.io/numba-cuda/user/kernels.html), sección Kernel invocation y Absolute positions; [instalación](https://nvidia.github.io/numba-cuda/user/installation.html).
3. CuPy: [asarray](https://docs.cupy.dev/en/stable/reference/generated/cupy.asarray.html), [asnumpy](https://docs.cupy.dev/en/stable/reference/generated/cupy.asnumpy.html), [instalación](https://docs.cupy.dev/en/stable/install.html), [CUPY_TF32](https://docs.cupy.dev/en/stable/reference/environment.html), [Benchmarking](https://docs.cupy.dev/en/stable/user_guide/performance.html).
4. [NumPy assert_allclose](https://numpy.org/doc/stable/reference/generated/numpy.testing.assert_allclose.html) y [matmul](https://numpy.org/doc/stable/reference/generated/numpy.matmul.html); [MIT 18.013A §3.4](https://ocw.mit.edu/ans7870/18/18.013a/textbook/HTML/chapter03/section04.html).
5. [Lykov et al., Performance Evaluation and Acceleration of the QTensor Quantum Circuit Simulator on GPUs, 2021](https://web.ece.ucsb.edu/~zhengzhang/conf/2021_SC_GPU_QTensor.pdf#page=6), sección III-E.1 Matrix Multiplication, p.6.

**Siguiente control:** producción audiovisual y QA final de cada pieza aprobada, preservando los 25 hashes originales, reserva y calendario. Cualquier cambio material exige revisión visual. No sustituir la prueba GPU física por una simulación.
