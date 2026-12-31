# ES001 · Especial Intellecta — ¿Por qué TCP/IP no funciona igual en Marte?

**Estado:** propuesta aprobada 31/12/2026 01:22 ART y publicada tras QA final. Ver [recibo](PUBLICACION.json). No pertenece a ningún ciclo. Identificador independiente ES001, sin colisión con EP y CS.

**Formato:** vertical 9:16, narrador masculino rioplatense; pista instrumental synthwave autorizada del catálogo existente, acreditada y comprobada auditivamente antes de exportar; portada = primer fotograma. Publicación original espejo IG/TikTok. Duración objetivo 75–90 s. La muestra 3D es muda y acelerada; no es la edición final.

**Gancho:** «¿Y si confirmar que un paquete llegó te llevara casi 45 minutos?»
**Pregunta conductora:** «¿Por qué TCP/IP no funciona igual en Marte y qué se usa en el espacio profundo?»
**Regancho 1:** «Y la distancia no es lo peor: a veces desaparece el enlace».
**Regancho 2:** «Aunque aumentaras la velocidad del enlace, la respuesta seguiría llegando tarde».

## Guion y puesta en escena

| Tiempo estimado | Locución | Animación Manim |
|---|---|---|
| 0–8 s | Imaginá enviar un paquete a Marte y esperar casi cuarenta y cinco minutos para confirmar que llegó. ¿Por qué el Internet terrestre no funciona igual allá? | Dos planetas volumétricos, cámara orbital. El paquete luminoso cruza el espacio; aparece la pregunta. |
| 8–21 s | La información viaja como máximo a la velocidad de la luz en el vacío. Según su posición orbital, entre la Tierra y Marte hay aproximadamente tres a veintidós coma cuatro minutos de propagación por tramo. | Sol y dos órbitas esquemáticas 3D; evoluciona posición y segmento Tierra–Marte; t=d/c. Rótulo: distancias y tiempo no a escala; órbitas idealizadas. |
| 21–37 s | TCP establece una conexión con tres mensajes: SYN, SYN-ACK y ACK. Si un tramo tarda dieciocho minutos, la Tierra recibe el SYN-ACK a los treinta y seis; Marte recibe el último ACK a los cincuenta y cuatro. Eso sin pérdidas ni procesamiento. | Tres trayectorias sucesivas con relojes y flechas, instante de cada evento y dirección. El iniciador se establece al recibir SYN-ACK; servidor cuando recibe ACK final. |
| 37–48 s | Y la distancia no es lo peor. Durante la conjunción solar, el plasma del Sol puede degradar o interrumpir la comunicación. Los temporizadores, reintentos y el control de congestión de TCP se vuelven problemáticos. | Alineación Sol-Tierra-Marte en cámara oblicua, señal que desaparece en región coronal idealizada. No representa un bloqueo garantizado. |
| 48–62 s | Aunque aumentes el ancho de banda, no reducís la propagación. Con un megabit por segundo y treinta y seis minutos de ida y vuelta, el producto ancho de banda por retardo es doscientos setenta megabytes. | Tren animado de paquetes; BDP=R·RTT; cálculo en unidades coherentes. Ejemplo hipotético, no tasa real de misión. |
| 62–86 s | Por eso NASA desarrolla redes tolerantes a retrasos e interrupciones: DTN. Un nodo puede almacenar un bundle hasta que haya otro contacto y reenviarlo. Mirá cómo un repetidor orbital conserva los datos y los transmite después. TCP e IP no están prohibidos en Marte: pueden servir en enlaces adecuados. Lo que cambia es la arquitectura para conectar planetas. | Marte, rover, satélite con órbita inclinada en coordenadas X/Y/Z. El bundle queda en almacenamiento, orbita junto con el satélite y se reenvía a la Tierra al aparecer el contacto. Cierre con BPv7 / DTN. No implica que el sistema actual de exploración use BPv7 de extremo a extremo. |

## Auditoría teórica
- NASA, Mars Relay Network (geometría, 54,6–400,2 millones de km, ~3–22,4 min por trayecto): https://science.nasa.gov/mars/mars-relay-network/
- NASA/JPL, conjunción solar y plasma: https://www.nasa.gov/solar-system/whats-mars-solar-conjunction-and-why-does-it-matter/
- IETF, RFC 9293, TCP §3.5 (three-way handshake), §3.8 (retransmisión): https://www.rfc-editor.org/rfc/rfc9293.html
- IETF, RFC 2488 (BDP, retraso, pérdida y señales de congestión): https://www.rfc-editor.org/rfc/rfc2488.html
- IETF, RFC 6298 (RTO adaptativo): https://www.rfc-editor.org/rfc/rfc6298.html
- IETF, RFC 9171 (Bundle Protocol v7, store-carry-forward): https://www.rfc-editor.org/rfc/rfc9171.html
- IETF, RFC 9174 (TCP Convergence-Layer para BPv7; compatibilidad): https://www.rfc-editor.org/rfc/rfc9174.html
- NASA, Delay/Disruption Tolerant Networking: https://www.nasa.gov/communicating-with-missions/delay-disruption-tolerant-networking/

**Límites:** El título no afirma imposibilidad absoluta de TCP ni de IP. TCP es transporte e IP es capa de red; el problema es el uso de TCP extremo a extremo bajo las condiciones severas de espacio profundo. El RTO se adapta: no hay timeout fijo universal. TCP puede enviar varios segmentos sin esperar ACK individual; el BDP ilustra la cantidad de bits en vuelo para utilizar idealmente un enlace, no un límite absoluto de velocidad. DTN no elimina el retardo físico ni garantiza entrega si no hay contactos posteriores o expira el bundle. Órbitas, radios, tiempos y distancias visuales esquemáticos.
