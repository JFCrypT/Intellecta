# AGENTES IA: HERRAMIENTAS Y EJECUCIÓN

## Escena 1: ¿Cómo usa herramientas un agente?

Una herramienta es una función externa. El modelo propone una llamada estructurada. Es la aplicación la que valida y ejecuta la función, no el modelo por sí solo.

## Escena 2: Solicitud de función y contrato

La imagen muestra una llamada en formato JSON, no un esquema. El contrato requiere un identificador de tipo cadena, restringido a ese uno, sin argumentos extra. El entorno comprueba los argumentos, la herramienta y los permisos antes de ejecutar.

## Escena 3: Ejecutar: no es lo mismo que hablar

La función local simula un sensor. Para otro identificador devuelve un error. En un sistema real, la aplicación verifica previamente el esquema y los permisos.

## Escena 4: Observación y segunda herramienta

Después de leer las muestras ejecutamos otra operación: calcular la media. Con veintidós, veinticuatro y veintiséis obtenemos veinticuatro grados Celsius. Si la lista está vacía la función devuelve un error, no inventa un valor.

## Escena 5: Errores y reintentos acotados

Los errores también son observaciones. El agente puede corregir la llamada bajo límites. No se debe ejecutar ninguna acción fuera de los permisos autorizados.

## Escena 6: Registro y resultado final

El registro vincula cada llamada con sus resultados. Un texto no prueba ejecución. Hace falta la respuesta del entorno y su verificación.
