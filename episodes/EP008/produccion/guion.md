# EP008 · Diffie–Hellman — un secreto sin enviarlo
Versión visual v1.0 · pendiente de aprobación del propietario.
Duración objetivo: 75–85 s. Intercambio clásico sobre campo finito; parámetros didácticos.

| Escena | Narración |
|---|---|
| 1 | ¿Cómo pueden Alicia y Bruno acordar un secreto si cualquiera puede escuchar la conversación? Diffie–Hellman permite hacerlo sin transmitir ese secreto. |
| 2 | Primero acuerdan un número primo y un generador públicos. Para ver las cuentas, usamos veintitrés y cinco. Alicia elige seis en privado; Bruno, quince. |
| 3 | Alicia eleva cinco a la sexta potencia y calcula el resto al dividir por veintitrés. Obtiene ocho. Bruno hace lo mismo con quince y obtiene diecinueve. |
| 4 | Intercambian únicamente esos dos resultados. Pero acá viene lo interesante: ¿cómo llegan ambos al mismo secreto sin compartir sus exponentes privados? |
| 5 | Alicia eleva diecinueve a seis; Bruno, ocho a quince. Ambos calculan módulo veintitrés y obtienen dos. Es la misma potencia: cinco elevado al producto de sus exponentes. |
| 6 | Con números tan chicos cualquiera puede probar las posibilidades. En grupos criptográficos adecuados, obtener el secreto compartido a partir de los datos públicos es computacionalmente difícil para un adversario clásico. |
| 7 | Pero Diffie–Hellman, por sí solo, no autentica a los participantes. Los protocolos reales autentican el intercambio y derivan claves con una función especial. Esas claves permiten cifrar datos, por ejemplo, con AES. |

Hook: secreto sobre canal observable. Rehook: convergencia tras intercambiar A y B.
El resultado Z=2 es material secreto ilustrativo, no una clave AES ni una implementación segura.
