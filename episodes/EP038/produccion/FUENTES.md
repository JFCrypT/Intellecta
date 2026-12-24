# Fuentes primarias · EP038
- [FIPS 197, actualizado en 2023](https://csrc.nist.gov/pubs/fips/197/final): AES-128/192/256; todos con bloques de 128 bits. §3 estado por columnas; §4 GF(2^8), polinomio 0x11b; §5 CIPHER, SubBytes, ShiftRows, MixColumns, AddRoundKey y KEYEXPANSION. No hay MixColumns en última ronda.
- [NIST AES_Core128.pdf](https://csrc.nist.gov/CSRC/media/Projects/Cryptographic-Standards-and-Guidelines/documents/examples/AES_Core128.pdf), páginas 1–2: primer bloque, los 40 estados intermedios/finales cotejados directamente. ECB se usa solo como vector de prueba individual, no se aconseja para mensajes.
- [NIST SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final): modo GCM y requisitos de unicidad de IV/nonce por clave. AES por sí solo es un cifrador de bloque, no autentica ni constituye un protocolo.
- El algoritmo educativo de model.py no pretende resistencia a canales laterales. Usar bibliotecas auditadas.
