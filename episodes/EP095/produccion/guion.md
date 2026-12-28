# PASSKEYS Y WEBAUTHN — v1.1 aprobada

## Escena 1: Autenticar con criptografía asimétrica

Una passkey es una credencial de clave pública, vinculada al sitio autorizado. El servidor registra la clave pública, nunca recibe la privada. El autenticador puede gestionarla localmente o sincronizarla.

## Escena 2: Registro de una credencial

Al registrar la credencial, el servidor emite un desafío aleatorio. El autenticador crea la credencial; el servidor valida los datos y guarda la clave pública.

## Escena 3: Inicio de sesión: desafío y firma

En el inicio de sesión, se emite un desafío nuevo. El autenticador firma sus datos junto al hash SHA-256 del JSON del cliente. Ese JSON incluye desafío, origen y tipo de ceremonia.

## Escena 4: Verificación de la aserción

El sitio verifica desafío, tipo, origen, hash del RP, credencial y firma. La presencia de usuario es obligatoria en la aserción; la verificación si se exige. Controla la coherencia de los indicadores de respaldo, el contador y otros campos aplicables.

## Escena 5: ¿Por qué resiste phishing?

La credencial está vinculada al sitio; así resiste la suplantación del verificador. No elimina el riesgo de una sesión robada, un dispositivo o recuperación comprometidos.
