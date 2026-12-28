# TRANSFORMER: ATENCIÓN Q, K, V

## Escena 1: La atención conecta posiciones

La atención permite que una representación incorpore información de otras posiciones. Consultas y claves determinan la afinidad. La salida es una suma ponderada de valores.

## Escena 2: Q, K y V son proyecciones

En la atención sobre la misma entrada, se aplican tres matrices de pesos entrenables. Consultas y claves comparten dimensión por cabeza. Los valores pueden tener otra dimensión.

## Escena 3: Paso 1: similitud y escala

La consulta uno, cero tiene producto interno uno con la primera clave y cero con la segunda. Dividimos por raíz de dos. Obtenemos cero coma siete cero siete y cero.

## Escena 4: Paso 2: softmax y suma

Softmax convierte las puntuaciones en pesos: cerca de sesenta y siete y treinta y tres por ciento. Multiplicamos cada vector de valores por su peso y sumamos. Sin redondear antes, obtenemos uno coma tres cuatro cero y uno coma tres dos uno.

## Escena 5: Paso 3: máscara causal

La máscara suma menos infinito a cada puntuación futura. Después de normalizar, su peso es cero. La última consulta puede atender a ambas claves.

## Escena 6: Atención completa y código

El código en NumPy reproduce la última consulta, con las dos claves permitidas. No hace falta agregar máscara en este ejemplo. Con múltiples cabezas, se usan distintas proyecciones, se concatenan las salidas y se proyectan otra vez.

**Ajuste de producción no material:** cue 11: ambos modelos ASR transcriben “atender a ambas claves”. Se conserva la locución con la preposición, sin modificar el fotograma, las fórmulas ni el significado. La instrucción textual original de síntesis queda en cues.json.

**Retoma cue 10:** el AAC previo no permite confirmar la frase original con ASR. Se usa una formulación más breve de la misma operación; máscara causal y expresión matemática permanecen en el fotograma aprobado.
