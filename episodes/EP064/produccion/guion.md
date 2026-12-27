# ML-KEM: SECRETO COMPARTIDO

## Escena 1: ¿Cómo acordar una clave poscuántica?

Un mecanismo de encapsulación de claves permite establecer un secreto compartido sin enviarlo directamente. ML-KEM es el estándar FIPS doscientos tres, derivado de Kyber.

## Escena 2: Fundamento: Module-LWE

La seguridad se relaciona con Module Learning with Errors. El producto matricial tiene un pequeño error. En este ejemplo escalar, solo para ilustrar, cinco por tres más uno da dieciséis módulo diecisiete. En ML-KEM se utilizan polinomios y dimensiones mucho mayores.

## Escena 3: Encapsular con la clave pública

El emisor recibe la clave pública de encapsulación. Encapsula y obtiene dos resultados: un secreto de treinta y dos bytes y un ciphertext. Solo transmite el ciphertext.

## Escena 4: Decapsular con la clave privada

El receptor decapsula con su clave privada. Si la encapsulación es válida, ambos comparten el mismo secreto, salvo la diminuta probabilidad de fallo especificada. El estándar incorpora rechazo implícito para entradas inválidas de longitud válida.

## Escena 5: Aplicación a comunicaciones

En un protocolo, el secreto alimenta una derivación de claves. Después se usa cifrado autenticado, por ejemplo AES GCM. El KEM por sí solo no autentica a las partes: hacen falta las garantías del protocolo.
