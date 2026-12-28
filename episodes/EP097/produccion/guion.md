# MODULACIÓN DIGITAL: ASK, FSK Y PSK

## Escena 1: ¿Qué significa modular?

Modular consiste en cambiar un parámetro de una portadora en función de los datos. El modulador combina la señal de información con la portadora local. Después transmite la señal modulada por el canal.

## Escena 2: ASK: cambios de amplitud

En la modulación por amplitud, los símbolos se distinguen por el nivel de la portadora. Un caso binario enciende la portadora para uno y la suprime para cero.

## Escena 3: FSK: cambios de frecuencia

En la modulación por frecuencia, elegimos una frecuencia durante cada intervalo de símbolo. En el ejemplo hay dos o cuatro kilohertz, con igual amplitud. La fase depende de cómo implementemos la señal. Acá usamos ciclos enteros y mantenemos continuidad.

## Escena 4: PSK: cambios de fase

En la modulación por fase, cada símbolo selecciona un ángulo. Cero usa fase cero y uno usa ciento ochenta grados. La amplitud y frecuencia permanecen constantes.

## Escena 5: De la forma de onda a los bits

El receptor demodula la señal, decide qué símbolo recibió y recupera sus bits. La separación entre estados y las condiciones del canal influyen en los errores.
