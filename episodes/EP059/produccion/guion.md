# Linealización del péndulo invertido — narración final

## Escena 1

¿Por qué una ecuación lineal puede ayudarnos a estudiar un péndulo invertido? El modelo tiene una masa puntual, un brazo ideal y un pivote fijo. Medimos el ángulo desde la vertical superior. No es el modelo completo de un carro.

## Escena 2

En ausencia de rozamiento, la aceleración angular depende del seno del ángulo y del torque aplicado. Con ángulo, velocidad y torque nulos, tenemos una posición de equilibrio. Si el péndulo se desvía de la vertical, la gravedad lo aleja del equilibrio.

## Escena 3

Para ángulos pequeños expresados en radianes, el seno del ángulo se aproxima por el ángulo mismo. Así reemplazamos el seno por el ángulo y obtenemos una ecuación diferencial lineal.

## Escena 4

Comparemos ambos modelos sin torque, desde el reposo, con un brazo de un metro. Para cinco grados iniciales, las curvas permanecen muy cercanas. Con treinta grados iniciales, la diferencia aumenta rápidamente. La comparación termina a los seis décimos de segundo. No estamos aplicando un controlador.

## Escena 5

El modelo lineal tiene dos autovalores reales, de igual magnitud y signos opuestos. El positivo indica que el equilibrio superior es inestable en lazo abierto. La linealización ayuda a diseñar control local, pero no garantiza estabilidad global.
