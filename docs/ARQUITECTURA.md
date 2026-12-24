# Arquitectura técnica

## Principios

- Componentes sustituibles y ejecución remota por trabajos.
- Persistencia de evidencia y trazabilidad de versiones.
- Separación estricta de producción real, experimentos y pruebas ficticias.
- Ninguna credencial en Git; secretos en almacenes autorizados.
- Costo incremental cero durante el piloto, con bloqueo efectivo de cargos.
- Ante un filtro crítico pendiente, cuarentena; no se reduce el umbral de calidad.
- Un episodio activo por vez; aprobación y conciliación por destino antes de elegir el siguiente. Entregas privadas por lote de cinco, separadas de publicación.

## Componentes y contratos

| Componente | Entrada → salida | Implementación |
|---|---|---|
| Investigación | Fuentes autorizadas → candidato y referencias | Proceso asistido; automatización futura |
| Dirección y validación | Candidato → guion, fuentes, storyboard, evidencia científica | Proceso asistido; validación del piloto archivada |
| TTS | Frases → WAV por frase y metadatos | Orpheus Rioplatense 1795 masculino, probado en Dot Cloud CPU. La API anterior solo es antecedente. |
| Animación | Modelo y storyboard → fotogramas | Render procedimental de EP001 probado en producción. Hay implementaciones/casos históricos; no equivalen a episodios aprobados ni a un motor temático general. |
| Montaje | Fotogramas y frases → MP4, SRT, datos de sincronización | Montaje EP001 funcional con stems, subtítulos y sincronización; remaster por parámetros y copia H.264. |
| QA | Artefactos y evidencias → filtros críticos | EP001 aprobado con controles científicos, técnicos, visuales, legales y análisis perceptivo automatizado sobre audio real; no equivale a escucha humana. |
| Coordinación | Registro de episodio + filtros → trabajo y eventos | Ocho ciclos programados de Dot; el SQLite del repositorio es un prototipo independiente, con cola local y simulaciones. |
| Publicación | Trabajo autorizado → recibo por plataforma | Operación real comprobada vía Buffer web Free: [Instagram](https://www.instagram.com/reel/DhPVB3cAnew/) y [TikTok](https://www.tiktok.com/@intellecta.knowledge/video/7721999769891147028). Los adaptadores del repositorio siguen simulados, sin conexión de API con Buffer. |
| Métricas | Reportes oficiales → observaciones y experimentos | Consultas nativas y datos disponibles en Buffer, con límites; sin extracción recurrente integrada verificada. |
| Supervisión | Estado persistido → dashboard y pausa | Prototipo FastAPI en loopback, probado en entorno remoto; no hospedado ni productivo. |

## Persistencia

`episodios`: identificador versionado, título, versión, hash SHA-256, filtros, estado, evidencia y marca de simulación. No se sobrescribe evidencia de una versión.

`trabajos`: episodio, plataforma, clave única, estado, intentos, disponibilidad, reserva temporal y recibo. Los reclamos usan transacciones SQLite inmediatas, evitando que dos workers reclamen el mismo trabajo. La reserva vencida se recupera; cuando existe un recibo durable, se finaliza sin repetir acción.

`recibos`: identificador único de trabajo y resultado ficticio. No representa una llamada externa.

`eventos`: historial de registro, programa, reserva, reintento, pausa, recuperación y finalización.

Los ocho filtros obligatorios abarcan rigor científico, originalidad, licencias, acento argentino, sincronización, formato, umbral visual y cumplimiento. El registro real de EP001 no hereda las aprobaciones ficticias del escenario DEMO. Los enlaces/recibos reales se conservan como evidencia por plataforma en [Operación](OPERACION.md), no como efectos producidos por las tablas del prototipo.

La protección de idempotencia simulada no prueba idempotencia de una API externa: una futura integración requiere claves por plataforma, reconciliación de estados y pruebas ante respuestas inciertas. La publicación por Buffer web aplica control operacional de recibos y no convierte la idempotencia simulada en una garantía transaccional real.

SQLite requiere un volumen persistente y respaldos; un runner efímero no sirve como base operativa permanente. La prueba actual usa un solo archivo en el entorno de ejecución. No se comparte SQLite por red ni se declara una base productiva desplegada.

## Seguridad

Dashboard con autenticación HTTP Basic, contraseña desde variable de entorno, acceso en loopback, protección de cambios por cabecera explícita y sin documentación OpenAPI pública. Antes de desplegarlo, exigir TLS y proxy/identidad privada, gestión segura de secretos, registro de accesos y revisión de seguridad. Nunca exponer el servicio HTTP directamente a internet. No incorpora un sistema multiusuario ni autorización granular.

## Infraestructura

Dot Cloud aporta CPU, Python y FFmpeg; los ocho ciclos flexibles son turnos de coordinación, no un proceso persistente. GitHub Actions se reserva únicamente para validación acotada de software y nunca para publicar ni entregar medios. Usar almacenamiento audio/visual privado y entregar un ZIP por cinco finales aprobados (remanente real al cerrar el catálogo inicial), hasta verificar Drive, sin código duplicado. No se usan recursos físicos del propietario ni servicios pagos.

## Cola prioritaria de producción (v0.5)

El planificador editorial autónomo y el panel de pedidos manuales alimentan una cola común, distinta de la cola de publicación. Prioridad manual estricta, FIFO dentro de cada categoría, una sola reserva activa y sin interrupción de trabajos en curso. La selección de prioridad no depende del texto. Las condiciones de calidad siguen siendo las mismas para cualquier origen. Ver [pedidos prioritarios](PEDIDOS_PRIORITARIOS.md). El worker temático general no está conectado.

El dashboard y el planificador mantienen el contrato de prioridad, pero no hay consumo temático desatendido ni conexión con las cuentas de Buffer. La producción secuencial sigue a cargo de Dot. Para los límites y tareas pendientes, ver [infraestructura](INFRAESTRUCTURA.md).

## Audio, montaje y verificación
`src/audio/musica.py` admite pista externa con atenuación; la cortina procedimental queda desactivada: el montaje requiere una pista existente autorizada. `src/voz/montaje.py` conserva stems y sincronización. `scripts/ajustar_mezcla_ep001.py` recompone la mezcla desde esos stems sin recodificar H.264 y `scripts/verificar_asr_video.py` verifica el AAC de la pieza exportada por escena. El ASR no dicta aprobación perceptiva o publicación. Ver [reproducción de EP001](../episodes/EP001/produccion/QA_FINAL_EP001.md).

## Preparación para ejecución local · 24/12/2026
La operación efectiva y las interfaces de migración se distinguen en [MIGRACION_LOCAL.md](MIGRACION_LOCAL.md). Los scripts de diagnóstico y preproducción no publican, no sintetizan voz ni música y conservan los manifiestos de las versiones aprobadas. Las piezas históricas y el dashboard prototipo no se confunden con una infraestructura productiva.
