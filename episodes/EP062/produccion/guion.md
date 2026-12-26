# CIRCUITO DE BELL

## Escena 1: Dos qubits, cuatro amplitudes

¿Cómo se forma un par entrelazado? Dos qubits se representan con cuatro amplitudes. Inicializamos los dos en cero.

## Escena 2: Primero Hadamard

Primero aplicamos Hadamard al control y dejamos el objetivo igual. Aparecen dos términos, pero todavía tenemos un producto de estados.

## Escena 3: Luego CNOT

Ahora C NOT transforma el término uno cero en uno uno. El resultado es el estado de Bell fi más, un estado entrelazado.

## Escena 4: Medición conjunta

Al medir en Z observamos cero cero o uno uno, con igual probabilidad. Cada medición local sigue siendo aleatoria. Esto no permite comunicación superlumínica.

## Escena 5: Simulación en Python

Podés reproducirlo en Python con NumPy. El producto tensorial construye Hadamard sobre el primer qubit, y luego multiplicamos por C NOT. Los módulos cuadrados dan las probabilidades.
