- NIST FIPS 203 (13/08/2024), https://csrc.nist.gov/pubs/fips/203/final . Ver errata potencial publicada 17/11/2025 al producir.
- OpenSSL 3.5, mecanismo EVP_KEM ML-KEM; prueba CLI pkeyutl -encap/-decap, sin almacenar secretos.
- Aritmética de juguete LWE sobre enteros mod 17; no implementación ML-KEM, no seguridad. Álgebra ML-KEM usa Rq=Zq[X]/(X^256+1), q=3329.

## Auditoría v3 (24/12/2026)
- FIPS 203 §§4.1 y 6, tabla de parámetros y algoritmos ML-KEM.KeyGen, ML-KEM.Encaps, ML-KEM.Decaps e internos. El rechazo implícito responde a la comparación del recifrado, no a una garantía absoluta de detectar cualquier alteración ni a validación de tamaños incorrectos; la API puede rechazar entradas fuera de formato.
- Revisión de la página oficial confirma que el estándar final sigue vigente y la nota de errata potencial del 17/11/2025 sigue publicada. No se implementan primitivas desde cero; ejemplos de juguete y prueba con OpenSSL.
