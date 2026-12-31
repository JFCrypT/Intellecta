# Locuciones sugeridas (sin grabar)
1. ¿Por qué TCP/IP no funciona igual en Marte? Si una señal tarda dieciocho minutos en llegar, responder lleva treinta y seis. 
2. La información viaja como máximo a la velocidad de la luz en el vacío. NASA indica distancias que cambian de 54,6 a 400,2 millones de kilómetros, alrededor de tres a veintidós coma cuatro minutos por tramo. No está dibujado a escala.
3. Para abrir una conexión, TCP usa SYN, SYN-ACK y ACK. A los dieciocho minutos llega SYN a Marte; a los treinta y seis Tierra recibe SYN-ACK y establece la conexión. Marte se establece al recibir el ACK final a los cincuenta y cuatro. Todo sin pérdidas ni procesamiento.
4. Y la distancia no es lo peor. En conjunción solar, plasma de la corona puede degradar o interrumpir la comunicación. Los temporizadores se adaptan, pero la reacción ante pérdidas y congestión se vuelve complicada.
5. Aunque aumentes el ancho de banda, no acelerás la propagación. Con un megabit por segundo y treinta y seis minutos de ida y vuelta, el producto tasa por retardo es doscientos setenta megabytes de datos en vuelo para aprovechar el enlace idealmente. Es un ejemplo hipotético.
6. NASA desarrolla redes tolerantes a retrasos e interrupciones: DTN. Un nodo orbital recibe un bundle del rover. Si no hay contacto con la Tierra, lo almacena, transporta y reenvía cuando aparece la oportunidad. La órbita y contactos son esquemáticos.
7. TCP e IP no son imposibles allí. BPv7 puede usar TCPCLv4, por ejemplo, en enlaces adecuados. DTN no elimina el retardo físico ni garantiza la entrega; cambia cómo se diseñan las redes interplanetarias.

## Cronograma real del preliminar (el guion se ajustará al sincronizar voz final)
| Escena | Inicio–fin (s) | Animación |
|---|---:|---|
| 1 | 0–6,58 | Planetas 3D, envío y respuesta, payoff 18/36. |
| 2 | 6,58–16,46 | Órbitas y distancia; t=d/c; intervalo atribuido a NASA. |
| 3 | 16,46–30,25 | Handshake TCP 18/36/54, estados de conexión. |
| 4 | 30,25–38,13 | Conjunción y plasma solar, posible pérdida del enlace. |
| 5 | 38,13–47,75 | Igual tiempo de vuelo, diferente tasa, BDP 270 MB. |
| 6 | 47,75–61,63 | Recepción, almacenamiento orbital, contacto y reenvío DTN. |
| 7 | 61,63–68,42 | TCP/IP compatible en ciertos enlaces, BPv7/TCPCLv4, límites. |
