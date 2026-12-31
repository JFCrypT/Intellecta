# CPU y GPU · refactor v3

EP067 paralelismo CPU/GPU, EP068 código CUDA con Python, EP069 benchmark. Tres preliminares Manim CE 0.19.0 540×960 a 24 fps silenciosas, cinco láminas CS026 1080×1350. No publicados.

Fuente checkpoint exacto SHA256 cb541a17366e6cc4be7d0410f74a7dc1988523c59095f5abdca3868e673784d7. Los 5 PNG CS026 originales en el ZIP cotejados con el manifiesto; manifiesto contiene 25 registros, pero los restantes PNG originales no están incluidos, sí los contactos/videos previos de los episodios y la auditoría. Los scripts ejemplo_cuda.py y benchmark_cpu_gpu.py se reconstruyen de los fotogramas aprobados visibles, no se afirma igualdad binaria con los scripts originales que no estaban en el ZIP.

Paper Lykov et al. SC21 p6 III-E.1, 465×465 complex128: 16ms NumPy CPU, .3ms CuPy V100; autores ~50x, cociente redondeado 53.3x. 10×10: 5.8µs CPU NumPy y 27µs GPU PyTorch. No son puntos homogéneos de CuPy, ni mediciones propias, ni E2E. Benchmark propuesto independiente FP32, TF32 desactivado, calentamiento, mediana 7, sincronización del stream actual, validación. No se midió GPU física; la prueba de índice en CPU no es simulador CUDA ni benchmark. El ZIP histórico documenta una prueba previa del simulador CPU, diferenciada de este control.

QA: 170 combinaciones N/B; 250 productos pequeños contra oracle escalar; 40 tolerancias; 10 casos del cuerpo kernel con adaptador de índice CPU y tres comparaciones CPU FP32/FP64. Fuente NVIDIA, Numba-CUDA, CuPy, NumPy y paper original. QA_GPU.json con hashes/decodificación.

Reproducción: Manim CE 0.19, --fps 24 -r 540,960; escenas gpu_v3.py EP067 EP068 EP069 de a una. Copiar MP4 a videos/. Ejecutar python cs026.py, python qa_gpu_v3.py, python contacts.py. Narración, música autorizada y QC audiovisual posterior pendientes; no publicación.
