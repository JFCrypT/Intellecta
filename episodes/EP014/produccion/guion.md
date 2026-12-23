# EP014 — Navier–Stokes: existencia y suavidad (versión 3, visualización publicada por OpenAI)

## Narración por escena
1. ¿Puede la velocidad de un fluido crecer sin límite en un tiempo finito? Esta pregunta es el corazón de uno de los problemas del milenio: Navier–Stokes.
2. Las ecuaciones describen el movimiento de un fluido continuo. La aceleración local y el transporte convectivo se equilibran con la presión, la difusión viscosa y una fuerza externa. Acá la presión está dividida por la densidad.
3. En un fluido incompresible la divergencia del campo de velocidades vale cero. Un elemento puede deformarse sin cambiar su volumen.
4. Pero entonces, ¿por qué la viscosidad no alcanza para evitar toda singularidad? En este ejemplo exacto de flujo de corte, la velocidad se atenúa exponencialmente. Sin embargo, no todos los flujos tienen esa estructura simple.
5. Incluso si la energía total es finita, una región cada vez más pequeña podría concentrar velocidades muy grandes. El ejemplo de escalas muestra esa posibilidad matemática, no una solución de las ecuaciones.
6. El enunciado oficial ofrece cuatro alternativas. Dos piden demostrar existencia y suavidad global sin fuerza externa; otras dos admiten una fuerza externa y buscan un contraejemplo. Difieren también en el dominio espacial.
7. En septiembre de dos mil veintiséis, OpenAI anunció una prueba y una formalización en Lean. Según el resultado, un fluido inicialmente en reposo, sometido a una fuerza externa suave, desarrolla una singularidad con energía finita. En esta imagen de OpenAI, el fluido gira en espiral hacia el eje y se estira axialmente; el color naranja indica una mayor velocidad angular. El resultado se refiere a las alternativas C y D, no demuestra ruptura sin fuerza.
8. Lean es un lenguaje de programación y asistente de demostración. Expresa teoremas y pruebas en un lenguaje formal; su núcleo comprueba que la prueba corresponde al enunciado. La carpeta de Navier–Stokes contiene más de cuatrocientas veintinueve mil líneas de texto fuente en ochocientos dieciséis archivos. Revisar y comprender esa construcción de forma humana es un desafío diferente de verificarla automáticamente.
9. Al veintitrés de diciembre, Clay reconoce los anuncios y mantiene el problema activo mientras se estudia su alcance y aceptación. La distinción entre el caso con fuerza y el caso sin fuerza es fundamental. ¿Conocías la diferencia?

## Visual
Nueve fotogramas, 1080 × 1920, identidad oficial. La escena 1 es un esquema conceptual. La escena 7 comenta una visualización original publicada por OpenAI (sin modificarla, con fuente y atribución; no se afirma que la imagen sea una demostración). Escena 3 es un ejemplo seccional de conservación de área con tercera dimensión no deformada. Escena 4 es la solución de corte periódica exacta y no el caso de singularidad. Escena 5 ilustra escalas de energía, no una solución de Navier–Stokes.
