# CONTRASEÑAS Y ARGON2ID — v1.1 aprobada

## Escena 1: Guardar contraseñas sin guardarlas

No guardamos contraseñas en claro ni cifradas de forma reversible. Usamos una derivación especializada con costo configurable, como Argon2id.

## Escena 2: Salt: valores distintos por registro

Generamos un salt aleatorio distinto en cada nuevo registro de contraseña. Se conserva el salt y se reutiliza al verificar. No es secreto ni sustituye una contraseña fuerte.

## Escena 3: Argon2id: costo configurable

La segunda recomendación del RFC nueve mil ciento seis usa sesenta y cuatro mebibytes. Tres pasadas, cuatro vías, salt de dieciséis bytes y resultado de treinta y dos bytes. Hay que ajustar el costo a recursos y políticas.

## Escena 4: Registro en Python

El ejemplo en Python usa la biblioteca cryptography desde la versión cuarenta y cinco. Guardamos el formato PHC con parámetros, salt y resultado, nunca la contraseña.

## Escena 5: Verificar sin comparar texto claro

La biblioteca reutiliza los parámetros del registro y verifica el valor presentado. Si no coincide, se rechaza sin revelar detalles. Limitamos intentos y protegemos comunicaciones y recuperación de cuenta.
