# GPU / CUDA — propuesta de fotogramas v1.0
**Estado:** pendiente de aprobación visual y segunda auditoría posterior; no hay MP4 ni publicación.

## Fuentes primarias
- NVIDIA, *CUDA Programming Guide*, 1.2 Programming Model: https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html (CPU y GPU, host/device, lanzamiento, grilla, bloques y SM).
- NVIDIA, *Writing SIMT Kernels*, §2.3: https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/writing-cuda-kernels.html (índice y distribución). §3.2: https://docs.nvidia.com/cuda/cuda-programming-guide/03-advanced/advanced-kernel-programming.html (warps y divergencia).
- NVIDIA, *Asynchronous Execution*, §2.5: https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/asynchronous-execution.html (operaciones asíncronas, sincronización y transferencias).
- NVIDIA, *Intro to CUDA Python*, §2.2: https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/intro-to-cuda-python.html (CuPy, numba.cuda, kernels propios).
- NVIDIA Numba-CUDA, *Installation*: https://nvidia.github.io/numba-cuda/user/installation.html (cu12/cu13 y driver); https://nvidia.github.io/numba-cuda/user/kernels.html (cuda.jit, grid y límite); https://nvidia.github.io/numba-cuda/user/memory.html (to_device, device_array_like, copy_to_host).
- CuPy, *Installation*: https://docs.cupy.dev/en/stable/install.html (ejemplos CUDA 12/13, extra ctk y driver); *Performance Best Practices*: https://docs.cupy.dev/en/latest/user_guide/performance.html (warm-up, repetición y sincronización). Memoria de arrays y transferencia: https://docs.cupy.dev/en/stable/user_guide/basic.html .
- University of Luxembourg HPC/NCC, Step 3 y 4: https://uniluxembourg.gitlab.io/hpc/ncc-luxembourg/Trainings/courses/python-gpu-acceleration/practical/ (separar tiempo del kernel, cálculo con datos residentes, flujo extremo a extremo; CPU y GPU deben usar entradas equivalentes).
- Lykov, D.; Chen, A.; Chen, H.; Keipert, K.; Zhang, Z.; Gibbs, T.; Alexeev, Y. *Performance Evaluation and Acceleration of the QTensor Quantum Circuit Simulator on GPUs* (2021), §II-E.1 método, §III resultados equipo DGX-2/V100 CUDA 11.0; §III-E.1 p.6, Table III: https://web.ece.ucsb.edu/~zhengzhang/conf/2021_SC_GPU_QTensor.pdf#page=6. En matrices 465×465 complex128, 16 ms NumPy CPU vs 0,3 ms CuPy GPU. La publicación reporta ~50×; con los tiempos redondeados la división da 53,3×, compatible con ese orden de magnitud. Para 10×10, 5,8 µs NumPy CPU vs 27 µs **PyTorch** GPU (no CuPy). No presentar como curva homogénea ni como medición propia; el estudio usa arrays aleatorios de cada backend y tiempos de la operación, no certifica un flujo completo con transferencias.

## Verificación previa
- Suma de vectores 4 posiciones, producto matricial 2×2, índice de 4 bloques ×256 y 24 hilos sobrantes verificados independientemente en NumPy.
- Comparación de 16 / 0,3 y 5,8 / 27 verificada.
- Script completo de benchmark FP32 con entradas idénticas, warm-up (CPU, GPU, flujo completo), mediana de 7, sincronización explícita, verificación de error y reporte de hardware; compilación sintáctica PASS. Modo CPU-only ejecutado para 128/512/1024/2048 con siete mediciones cada una. Los tiempos de CPU-only son internos y no se comparan con la V100 del artículo.
- Dot Cloud no dispone de GPU/driver (nvidia-smi/archivos de dispositivo ausentes); Google Colab muestra inicio de sesión requerido. No hay ejecución propia real de GPU por ahora; se entrega código reproducible y se cita el resultado real publicado. No presentar la salida de ejemplos GPU como observada: es salida esperada. La auditoría final posterior a aprobación debe declarar este límite.
- Revisión visual de todos los fotogramas y las fichas; variación interna de contenido en cuadros de animación analizada por código. Sin audio ni publicación antes de aprobación específica.

Revisión posterior de preproducción: [auditoría GPU v1.1](../../../docs/REVISION_TEORICA_GPU_v1.1.md). La versión v1.0 queda retirada; Numba-CUDA simulator prueba el kernel exacto en CPU, no ejecución física GPU.
