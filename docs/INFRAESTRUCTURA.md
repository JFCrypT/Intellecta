# Infraestructura online: decisión técnica v0.4

## Separación de funciones

GitHub conserva el código y las evidencias técnicas versionadas. GitHub Actions ejecuta pruebas de integración del proyecto, no una aplicación serverless ni una factoría recurrente de contenidos. La prueba audiovisual reproduce el caso EP001 para validar el software. Sus ejecuciones son efímeras y la evidencia de Actions vence; el almacenamiento operativo duradero y el servicio recurrente serán externos.

Los términos de GitHub limitan los runners alojados a actividades relacionadas con el ciclo de vida del proyecto de software, y prohíben usos desproporcionados de los servidores. Por ello se mantiene deshabilitada toda programación automática del workflow. Ver [condiciones oficiales](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#actions).

## Candidato de producción: Modal

Modal Functions permite empaquetar un pipeline propio, ejecutar trabajos CPU/GPU por demanda y montar volúmenes persistentes. La documentación vigente informa para Starter USD 30 de cómputo incluido por mes y un límite de gasto neto que puede detener cargas que excedan los créditos. Las API de modelos tienen una facturación diferente y no se usarán en este piloto.

**No se ha creado una cuenta ni lanzado un workload en Modal.** Se deberá comprobar, en el panel real del workspace, la elegibilidad regional y del plan, el límite efectivo de USD 0 de cargos netos (incluyendo almacenamiento y operaciones pertinentes) y la experiencia de autenticación. No habilitar facturación de excedentes.

Diseño candidato:

- Función CPU de 2 vCPU equivalentes y 8 GiB de RAM para el primer benchmark.
- Volumen persistente para pesos verificados, archivos de trabajo, MP4 y evidencias. Escritura de resultados por trabajo y un único escritor de SQLite, evitando concurrencia sobre el mismo archivo.
- Trabajos por demanda, timeout y reintentos acotados. Programador y cola de producción solo después de probar costos, licencias, almacenamiento y recuperación. Sin servicio activo permanente si no es necesario.
- Descarga de modelos una sola vez, verificación de SHA y reuso en volumen; no distribuir los pesos.
- API de modelos, GPUs y publicación real inicialmente deshabilitadas.

Estimación ilustrativa de cómputo Modal Functions (preemptible, región base, tarifas de 21/12/2026): USD 0,0000131 por núcleo físico segundo y USD 0,00000222 por GiB segundo. Con 1 núcleo físico (2 vCPU) y 8 GiB durante 600 s, el valor de lista sería aproximadamente USD 0,0185 por trabajo, antes de créditos. Treinta trabajos de esa configuración consumirían aprox. USD 0,56 de cómputo; no incluye imagen, transferencias, almacenamiento, reintentos, procesos adicionales ni otras tarifas. No sustituye la prueba de facturación real, no implica que se pueda lanzar sin verificar límite de gasto.

Fuentes consultadas:
- https://modal.com/pricing
- https://modal.com/docs/guide/budgets
- https://modal.com/docs/guide/volumes
- https://modal.com/docs/guide/billing

## Condiciones para elegir runtime

1. Ejecución completa desde pesos verificados, sin equipo del propietario.
2. Persistencia comprobada de resultados y recuperación de un trabajo interrumpido.
3. Autorización de uso, costo real medido y protección de gasto neto.
4. Validación de concurrencia, aislamiento, seguridad y autenticación.
5. Licencia de voz y calidad de contenido aprobadas antes de activar publicación.

En caso de no acreditar estas condiciones, mantener producción asistida remota y resultados en cuarentena. No sustituir por un equipo doméstico ni por automatización no autorizada de interfaces web.

## Benchmark ejecutado

La ejecución de validación reproducible en CPU remota de ChatGPT (afinidad de dos CPU, hilos TTS acotados a dos) tardó 244 segundos excluyendo descarga e instalación; 786 cuadros y transcripción normalizada sin discrepancias. La cifra de 600 segundos de la estimación anterior conserva margen, no es tiempo medido en Modal. No se extrapola el costo de este entorno como factura de otro proveedor.
