# CS013 – TCP/IP (versión candidata 2)

**Estado:** original generada por código, QA técnico/visual previo a aprobación visual del propietario. Cuatro PNG 1080 × 1350 (4:5), orden 01 capas, 02 comparación OSI–TCP/IP, 03 encapsulación, 04 encaminamiento.

## Fuentes primarias verificadas
- IETF / RFC Editor, [RFC 1122, Requirements for Internet Hosts — Communication Layers](https://www.rfc-editor.org/rfc/rfc1122.html), arquitectura de cuatro capas.
- [RFC 9293, Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293.html): servicio de flujo fiable ordenado y cabecera de TCP mínima de 20 bytes.
- [RFC 768, User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768.html) y [RFC 8085, UDP Usage Guidelines](https://www.rfc-editor.org/info/rfc8085/): datagramas, 8 bytes de cabecera, sin entrega fiable/orden garantizados.
- [RFC 791, Internet Protocol](https://www.rfc-editor.org/rfc/rfc791.html), IPv4 mínimo de 20 bytes y TTL. [RFC 1812, Requirements for IPv4 Routers](https://www.rfc-editor.org/info/rfc1812/), TTL y encaminamiento.
- [RFC 826, ARP](https://www.rfc-editor.org/info/rfc826/), resolución IP a enlace Ethernet, y [RFC 894, IP Datagram over Ethernet](https://www.rfc-editor.org/info/rfc894/), encapsulación de IPv4 sobre Ethernet.
- [RFC 5737, IPv4 Address Blocks Reserved for Documentation](https://www.rfc-editor.org/rfc/rfc5737.html), direcciones no reales de documentación. 
- [RFC 9308, QUIC Transport applicability](https://www.rfc-editor.org/rfc/rfc9308.html), puertos como demultiplexación de extremos, no identificación infalible de aplicaciones.

## Comprobaciones
- Capas nombradas de la arquitectura Internet (aplicación, transporte, internet, acceso al medio/red), se aclara modelo OSI de 7 capas distinto. Protocolos y unidades asignados según función: datos/mensajes; segmento TCP o datagrama UDP; paquete IP; trama o representación física de enlace. Wi-Fi/Ethernet como ejemplo de acceso.
- Encapsulación esquemática (barras no a escala): ejemplo 100 B de datos en un segmento TCP con cabeceras mínimas de 20 B TCP y 20 B IPv4; Ethernet II 14 B cabecera + 140 B payload + 4 B FCS = 158 B; no requiere padding, no incluye VLAN, preámbulo ni IFG. Script verifica 100/120/140/158 B. UDP cabecera 8 B. TCP flujo no conserva límites de mensajes; no se promete ausencia de pérdidas a nivel IP.
- Ruta ilustrativa LAN 1 192.0.2.0/24 y LAN 2 198.51.100.0/24, direcciones reservadas para documentación. A 192.0.2.10/24 y B 198.51.100.20/24; gateways 192.0.2.1 y 198.51.100.1 en respectivas subredes. Script comprueba pertenencia y redes distintas. ARP resuelve MAC de siguiente salto si no está en caché, router reencapsula, decrementa TTL al menos una unidad; IP extremo a extremo constantes en este ejemplo sin NAT. No confundir MAC de siguiente salto con direccionamiento IP ni puerto de transporte con garantía de identificar protocolo de aplicación.
- Inspección visual de las cuatro imágenes, legibilidad y ausencia de cortes; tamaños, etiquetas y conexiones derivados de código. No se copió material gráfico de terceros ni se realizó tráfico real.

## Reproducción
Desde `cheat-sheets-reserva/`: `python CS013/generar.py`. Ver `MANIFEST_REVISION.json`.

## Revisión v2
Las preguntas 6 y 11 de la guía de comunicaciones piden identificar ambos modelos, sus capas y funciones, y ubicar el cifrado. La segunda lámina añade la comparación funcional aproximada de siete y cuatro capas, sin identificarlas una a una, y ejemplos TLS, IPsec y MACsec. Cotejo con notas del curso y arquitectura Internet. Se conservan las verificaciones de encapsulación y ejemplo IPv4. Cuatro imágenes inspeccionadas.
