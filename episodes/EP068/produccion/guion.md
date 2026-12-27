# PROGRAMÁ EN GPU CON PYTHON

## Escena 1: CUDA desde Python

Para correr código en una GPU NVIDIA desde Python podemos usar CuPy, una biblioteca de arrays acelerados, o definir kernels con Numba-CUDA. Ambos requieren una GPU y un entorno CUDA compatible.

## Escena 2: Prepará el entorno CUDA

Con nvidia-smi verificamos si existe una GPU NVIDIA y el estado de su driver. En un entorno virtual compatible con CUDA doce podemos instalar CuPy y Numba-CUDA desde PyPI. Si el entorno usa otra versión, consultamos las instrucciones oficiales.

## Escena 3: El mismo cálculo en CPU y GPU

Creamos dos vectores en NumPy, residentes en RAM. Con CuPy copiamos los mismos vectores a la GPU, sumamos y recuperamos el resultado. En CPU y GPU, la expresión de suma tiene la misma forma.

## Escena 4: De RAM a VRAM y de regreso

CuPy asarray copia un array NumPy a memoria de dispositivo. Asnumpy recupera el resultado en RAM. Si hay varias operaciones encadenadas, suele convenir mantener los arrays en la GPU.

## Escena 5: Creá tu propio kernel

Con Numba-CUDA usamos el decorador cuda jit para declarar un kernel que se ejecuta en la GPU y se lanza desde el host. Cada hilo obtiene su índice mediante cuda grid uno. Si el índice es válido, calcula una entrada del resultado.

## Escena 6: Lanzá el kernel desde el host

Para mil elementos elegimos doscientos cincuenta y seis hilos por bloque. Cuatro bloques cubren los mil elementos. Los veinticuatro índices sobrantes no acceden al array gracias al control de límite.

## Escena 7: Comprobá el resultado

Tras lanzar el kernel, copiamos el array de salida a RAM; esta copia espera el trabajo correspondiente. Comprobamos la salida frente a NumPy. Para cada valor finito, el error absoluto debe ser menor o igual a la tolerancia absoluta más la tolerancia relativa por el módulo de la referencia CPU.
