# PKI, X.509 Y TLS 1.3 — v1.1 aprobada

## Escena 1: ¿Cómo verifica HTTPS un servidor?

TLS permite construir un canal seguro. En HTTPS habitual se autentica el servidor. El certificado vincula identidad y clave pública, no garantiza que el sitio sea honesto.

## Escena 2: Cadena de confianza X.509

La cadena se valida hasta un ancla de confianza, por ejemplo una autoridad raíz. Se comprueba vigencia, restricciones, políticas, revocación según corresponda e identidad del servicio.

## Escena 3: Handshake: claves compartidas

En un acuerdo efímero cada extremo aporta su clave pública y obtiene el mismo secreto. TLS deriva claves con HKDF. El secreto compartido no se transmite.

## Escena 4: Handshake: autenticar y finalizar

Tras los saludos iniciales se cifran los mensajes de negociación siguientes. El servidor firma datos con prefijo, contexto TLS y hash del transcript. Finished usa un HMAC sobre ese hash con la clave derivada de finalización. El cliente envía su mensaje Finished. No mostramos reanudación.

## Escena 5: Tres funciones, tres tipos de claves

Separamos la firma con la clave del certificado y el acuerdo efímero de secreto. Las claves simétricas derivadas por dirección protegen registros con cifrado autenticado.
