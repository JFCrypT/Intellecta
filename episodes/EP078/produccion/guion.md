# AGENTES IA: COOPERACIÓN Y QA

## Escena 1: ¿Por qué varios agentes?

Un esquema multiagente distribuye roles. Un componente planifica y otro ejecuta. Otro comprueba la salida. Los roles se ilustran mediante funciones; no son una garantía de calidad.

## Escena 2: Un objetivo, roles coordinados

Para tres temperaturas el plan indica calcular media, máximo y aviso. El verificador recalcula todo desde las muestras originales, independientemente del informe.

## Escena 3: Detectar una salida incorrecta

Supongamos que la media propuesta es veinticinco, pero la referencia es veinticuatro. El error de un grado excede la tolerancia, aunque el máximo y el aviso coincidan.

## Escena 4: Un verificador independiente

La función valida muestras numéricas finitas y no vacías, y una tupla de tres campos. Rechaza entradas malformadas, campos no numéricos y aviso que no sea estrictamente booleano. Si las entradas son válidas recalcula media, máximo y regla de aviso.

## Escena 5: Retroalimentación y corrección acotada

Simulamos dos propuestas predefinidas. La primera falla y la segunda es aceptada. Si ambas fallaran, el coordinador informaría el fallo. No ejecutamos modelos de lenguaje reales.

## Escena 6: Medir si la cooperación aporta valor

Definimos la tasa de tareas aceptadas tras verificar sobre tareas evaluadas. El denominador es positivo. Compará calidad, coste y latencia contra una referencia bajo idénticas condiciones. La simulación no prueba que varios agentes sean mejores en general.
