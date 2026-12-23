# EP036 — Convolución
Preproducción visual v1.0, pendiente de aprobación. Tiempo objetivo 84 s, provisional hasta que se ajuste a la voz.

| Escena | Tiempo | Función editorial | Narración |
|---|---:|---|---|
| 1 | 0–8 s | Hook: dos rectángulos y un triángulo | ¿Cómo pueden dos pulsos rectangulares producir un triángulo? La respuesta es una operación matemática llamada convolución. |
| 2 | 8–20 s | Definición, cuatro pasos | Para cada instante, invertimos una función, la desplazamos, multiplicamos ambas e integramos el producto. Tau es la variable de integración. |
| 3 | 20–28 s | Funciones, ejemplo unitario | Consideremos dos pulsos de amplitud uno que duran una unidad de tiempo, desde cero hasta uno. |
| 4 | 28–39 s | Rehook con solapamiento en movimiento | Mirá lo que sucede cuando deslizamos uno sobre el otro. Solo contribuye la zona donde los pulsos se superponen. |
| 5 | 39–50 s | Resolución geométrica | El área aumenta linealmente hasta uno y luego disminuye hasta cero. Así aparece la forma triangular, sin multiplicar directamente los pulsos originales. |
| 6 | 50–62 s | Rehook de aplicación | ¿Y qué tiene que ver esto con un sistema de control? Si es lineal e invariante, con condiciones iniciales nulas, convolucionamos la entrada con la respuesta al impulso. En Laplace es un producto. |
| 7 | 62–75 s | Payoff aplicado: circuito RC | Por ejemplo, en un circuito RC, la respuesta al impulso es una exponencial decreciente. Convolucionala con un escalón de un voltio y obtenés la tensión del capacitor. |
| 8 | 75–84 s | Extensión discreta y CTA | En tiempo discreto, sumamos productos desplazados; con la transformada Z, se convierten en un producto. La convolución conecta señales con sistemas. ¿Dónde la aplicarías? |

Notas: se sigue la notación g(t) de respuesta al impulso de Ogata. Se define convolución general con límites infinitos y se reduce a [0,t] solo para entrada y sistema causales, t≥0 y respuesta de estado inicial nulo. RC pasabajos con salida sobre capacitor, T=RC>0. Dos pulsos son señales adimensionales en el ejemplo; el RC conserva voltios. El SRT definitivo se sincronizará a voz real. No se ha producido audio ni montaje final.
