# ML-DSA: FIRMA DIGITAL

## Escena 1: Firma digital poscuántica

¿Cómo firmar un documento frente a la amenaza cuántica? ML-DSA es el estándar FIPS doscientos cuatro, derivado de Dilithium. No oculta el mensaje: permite validar su integridad y la firma.

## Escena 2: Problemas de retículas

ML-DSA se apoya en problemas de retículas modulares, relacionados con Module-LWE y Module-SIS. Este último busca relaciones no nulas y cortas que satisfagan una ecuación modular. La ilustración bidimensional no representa los parámetros reales.

## Escena 3: Firmar: desafío y respuesta

El firmante genera un vector de enmascaramiento y un compromiso. El hash vincula ese compromiso con el mensaje y genera un desafío. La respuesta combina el enmascaramiento con parte del secreto. Se descartan respuestas que no cumplan las cotas.

## Escena 4: Verificar la firma

El verificador usa la clave pública, el mensaje y la firma. Reconstruye la información necesaria del compromiso y comprueba el desafío y las cotas. El resultado es aceptar o rechazar, no recuperar la clave privada.

## Escena 5: Tamaños y aplicaciones

Por ejemplo, ML-DSA cuarenta y cuatro usa una clave pública de mil trescientos doce bytes y una firma de dos mil cuatrocientos veinte. Se puede aplicar a firmware o documentos; la clave pública debe estar autenticada.
