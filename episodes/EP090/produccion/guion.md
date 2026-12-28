# AGENTE RAG: RESPONDER CON EVIDENCIA — v1.1 aprobada

## Escena 1: De la pregunta a la respuesta

Un agente ideal consulta el índice y comprueba la evidencia para la pregunta. Aquí simulamos solo una decisión mediante una regla, sin modelo generativo.

## Escena 2: Añadir citas verificables

Una cita identifica la fuente que debe respaldar una afirmación. El documento uno dice que la alarma se activa a treinta y cinco grados Celsius. Eso no equivale a un límite absoluto de operación.

## Escena 3: ¿Y si falta información?

Si falta evidencia, nos abstenemos o solicitamos otra fuente. El umbral de similitud por sí solo no garantiza respaldo.

## Escena 4: Decisión mínima reproducible

La tabla contiene tres hechos ficticios con sus fuentes. La regla devuelve el valor si conoce el campo; si no, se abstiene. No estamos ejecutando recuperación semántica ni generación.

## Escena 5: Evaluar más allá de la salida

Probamos tres consultas y obtenemos tres decisiones correctas, incluida la abstención. Es una prueba de lógica, no un benchmark de calidad de un modelo.
