- NIST SP 800-38A (2001), §6.1–6.5 y Apéndice F: https://csrc.nist.gov/pubs/sp/800/38/a/final . Revisión inicial en consulta hasta enero 2027, no sustituye el estándar final.
- NIST SP 800-38D (2007), §5–8: https://csrc.nist.gov/pubs/sp/800/38/d/final . GCM autenticación de datos asociados, unicidad IV.
- NIST FIPS 197 upd1: https://csrc.nist.gov/pubs/fips/197/final . AES como primitiva.
- Visuales originales, sin recursos externos; ejemplos de bloque de prueba, no criptosistema de producción.

## Auditoría v3 (24/12/2026)
- NIST SP 800-38A final §§6.1–6.5, apéndice F, y SP 800-38D §7.1 (función GCM-AE): H=E_K(0^128), J0 derivado del IV, S=GHASH_H de AAD y C con rellenos y longitudes, etiqueta completa T=E_K(J0) XOR S; no equiparar IV a ruido ni inferir que confidencialidad implica autenticación. El apéndice de ejemplos permite contrastar directamente los prefijos hexadecimales mostrados.
- La revisión inicial SP 800-38Ar1 (diciembre 2026) propone limitar ECB a usos explícitamente permitidos; todavía no sustituye al documento final: https://csrc.nist.gov/pubs/sp/800/38/a/r1/ipd .
- Los materiales de prácticas CryptoLab del propietario consultados contienen ECB/CBC/CFB-128/OFB/CTR/GCM y advertencia explícita de no presentar ECB como seguro para mensajes de varios bloques, consistente con el episodio; XTS es un modo especializado para almacenamiento, fuera del alcance.
