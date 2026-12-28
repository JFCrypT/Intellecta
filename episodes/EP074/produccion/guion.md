# EP074 v1.1

## Escena 1 — ¿Cómo mide una MCU?
Conectá un potenciómetro de diez kiloohms entre cinco volts y tierra, con cursor a A cero. El ADC entrega un código. El firmware decide si enciende el LED integrado en D trece.

## Escena 2 — GPIO: leer y escribir
Un GPIO es una entrada o salida de propósito general. Configurá su modo. Con resistencia interna pull-up, la entrada está alta en reposo y baja al cerrar el pulsador a tierra.

## Escena 3 — ADC: resolución
Un ADC de diez bits tiene mil veinticuatro códigos. Con cinco volts ideales, cada paso mide cuatro coma ochocientos ochenta y tres milivolts. La primera transición ideal está a medio paso. Resolución no equivale a exactitud.

## Escena 4 — Medí A0 con Arduino
Leemos analogRead y multiplicamos por cinco dividido mil veinticuatro. Una lectura de quinientos doce corresponde a dos coma cinco volts ideales. Calibrá la referencia real.

## Escena 5 — Eventos con interrupciones
Una interrupción externa en D dos atiende el flanco descendente. La rutina breve incrementa un contador volatile. El bucle lo copia atómicamente. Se desborda a dos elevado a treinta y dos; puede perder flancos demasiado rápidos.

## Escena 6 — Leer, calcular y actuar
Leemos el ADC, comparamos con quinientos doce, controlamos el LED e informamos el contador. Pausa de cien milisegundos, además del tiempo de ejecución. Usá señal digital compatible y antirrebote si hay pulsador.
