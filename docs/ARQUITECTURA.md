# Arquitectura técnica

## Principios

- Componentes sustituibles y ejecución remota por trabajos.
- Persistencia de evidencia y trazabilidad de versiones.
- Separación estricta de producción real, experimentos y pruebas ficticias.
- Ninguna credencial en Git; secretos en almacenes autorizados.
- Costo incremental cero durante el piloto, con bloqueo efectivo de cargos.
- Ante un filtro crítico pendiente, cuarentena; no se reduce el umbral de calidad.

## Componentes y contratos

| Componente | Entrada → salida | Implementación |
|---|---|---|
| Investigación | Fuentes autorizadas → candidato y referencias | Proceso asistido; automatización futura |
| Dirección y validación | Candidato → guion, fuentes, storyboard, evidencia científica | Proceso asistido; validación del piloto archivada |
| TTS | Frases → WAV por frase y metadatos | Orpheus experimental en CPU remota; SURUS bloqueado |
| Animación | Modelo y storyboard → fotogramas | Motores procedimentales EP001 y EP002, catálogo explícito; temas arbitrarios pendientes |
| Montaje | Fotogramas y frases → MP4, SRT, datos de sincronización | Implementado para dos temas, con un contrato común |
| QA | Artefactos y evidencias → filtros críticos | Controles técnicos implementados, revisión perceptiva/legal pendiente |
| Coordinación | Registro de episodio + filtros → trabajo y eventos | SQLite v0.3, prototipo de cola simulada |
| Publicación | Trabajo autorizado → recibo por plataforma | Exclusivamente simulada |
| Métricas | Reportes oficiales → observaciones y experimentos | Pendiente de integración |
| Supervisión | Estado persistido → dashboard y pausa | Prototipo FastAPI, probado en entorno remoto |

## Persistencia

`episodios`: identificador versionado, título, versión, hash SHA-256, filtros, estado, evidencia y marca de simulación. No se sobrescribe evidencia de una versión.

`trabajos`: episodio, plataforma, clave única, estado, intentos, disponibilidad, reserva temporal y recibo. Los reclamos usan transacciones SQLite inmediatas, evitando que dos workers reclamen el mismo trabajo. La reserva vencida se recupera; cuando existe un recibo durable, se finaliza sin repetir acción.

`recibos`: identificador único de trabajo y resultado ficticio. No representa una llamada externa.

`eventos`: historial de registro, programa, reserva, reintento, pausa, recuperación y finalización.

Los ocho filtros obligatorios abarcan rigor científico, originalidad, licencias, acento argentino, sincronización, formato, umbral visual y cumplimiento. El registro real de EP001 no hereda las aprobaciones ficticias del escenario DEMO.

La protección de idempotencia simulada no prueba idempotencia de una API externa: una futura integración requiere claves por plataforma, reconciliación de estados y pruebas ante respuestas inciertas.

SQLite requiere un volumen persistente y respaldos; un runner efímero no sirve como base operativa permanente. La prueba actual usa un solo archivo en el entorno de ejecución. No se comparte SQLite por red ni se declara una base productiva desplegada.

## Seguridad

Dashboard con autenticación HTTP Basic, contraseña desde variable de entorno, acceso en loopback, protección de cambios por cabecera explícita y sin documentación OpenAPI pública. Antes de desplegarlo, exigir TLS y proxy/identidad privada, gestión segura de secretos, registro de accesos y revisión de seguridad. Nunca exponer el servicio HTTP directamente a internet. No incorpora un sistema multiusuario ni autorización granular.

## Infraestructura

GitHub Actions se propone para compilación, pruebas y reproducción del prototipo por trabajos explícitos; no se presupone un servidor continuo, ni se activa un cron recurrente. La infraestructura estable se seleccionará tras verificar capacidad, permisos, costos, persistencia y condiciones del proveedor.

## Cola prioritaria de producción (v0.5)

El planificador editorial autónomo y el panel de pedidos manuales alimentan una cola común, distinta de la cola de publicación. Prioridad manual estricta, FIFO dentro de cada categoría, una sola reserva activa y sin interrupción de trabajos en curso. La selección de prioridad no depende del texto. Las condiciones de calidad siguen siendo las mismas para cualquier origen. Ver [pedidos prioritarios](PEDIDOS_PRIORITARIOS.md). El worker temático general no está conectado.

La decisión v0.6 restringe el piloto a las herramientas ya disponibles y no elige un nuevo proveedor. Para los límites y tareas pendientes, ver [infraestructura](INFRAESTRUCTURA.md).

## Audio v0.7
`src/audio/musica.py` genera la cortina y mezcla con ducking; `src/voz/montaje.py` conserva pistas separadas. Los casos científicos históricos se preservan y se añaden dos revisiones con sus propios guiones.
