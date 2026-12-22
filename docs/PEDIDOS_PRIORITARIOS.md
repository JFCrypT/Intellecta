# Videos a pedido y prioridad de producción

El orden explícito del propietario en el [catálogo](CATALOGO.md) prevalece. Otros pedidos elegibles quedan documentados en el repo y se consideran por orden de llegada cuando se habilite el siguiente episodio. No interrumpen ni solapan el episodio activo. El formulario del dashboard fue parte del diseño original del 21/12, no de la recepción actual de pedidos.

**Estado vigente:** dashboard reservado y no hospedado (22/12/2026, 03:15 Argentina). Se conserva el diseño y el prototipo FastAPI/SQLite sin demo, despliegue, servicio contratado ni worker activo. Reactivar solo por indicación del propietario en la futura evolución hacia modelos completamente locales. La producción sigue en Dot Cloud y la publicación por Buffer web; ninguna usa esta cola.

## Diseño preservado del formulario y la cola (no activo)

- El dashboard autenticado dispone de un área **Generar video a pedido**, con un prompt libre de hasta 8000 caracteres, contador, confirmación de registro e identificador de solicitud.
- Los pedidos manuales y los candidatos automáticos ingresan en una misma cola de **producción**, independiente de la cola de publicación.
- Prioridad estricta no expropiativa: un episodio activo sigue corrigiéndose y reprocesándose hasta aprobar QA y registrar la gestión de los dos destinos. Recién entonces se selecciona el pedido manual pendiente más antiguo; si no hay, se considera el candidato automático elegible. El fallo técnico de un intento no habilita por sí solo otro episodio.
- Prevalece el orden explícito del propietario en [Catálogo](CATALOGO.md); entre otros pedidos manuales elegibles se respeta FIFO. No se suspende una tarea iniciada, ni se regeneran piezas terminadas por el solo hecho de recibir un pedido.
- La prioridad se aplica incluso durante el breve backoff de un pedido prioritario fallido: el candidato automático no lo adelanta. El prototipo limita reintentos técnicos y puede marcar una solicitud como fallida. Ese estado interno no autoriza saltar el episodio activo: se registra el bloqueo y se resuelve mediante la regla secuencial, no reservando otro episodio por anticipado.
- El prompt describe el contenido solicitado; no es una autorización para ejecutar instrucciones administrativas, revelar secretos, contratar servicios ni ignorar las premisas de Intellecta. Todo video conserva investigación, verificación científica, originalidad, identidad sonora argentina masculina y control de calidad.
- El origen manual no sustituye QA. Si se aprueba un episodio, gestionar su publicación sin esperar el lote ZIP y registrar cada destino antes de avanzar. La vía comprobada es Buffer web; no se dispara desde este formulario.
- Los pedidos pendientes se pueden cancelar; no se permite cancelar desde el panel un trabajo ya reservado. Pausar el sistema impide nuevas reservas, pero no interrumpe el trabajo activo.
- Las solicitudes, su orden, intentos, eventos y resultados persisten en SQLite. No hay una conexión activa con un worker de producción temática general: los prompts pueden encolarse, supervisarse y cancelarse, pero ningún render se inicia automáticamente desde el panel todavía.

## Implementación del prototipo (referencia)

`src/operacion/produccion.py` añade la tabla `solicitudes_produccion` a la base existente mediante migración aditiva e idempotente. El identificador autoincremental establece FIFO; la prioridad deriva únicamente de `origen` y no del texto del prompt. Se usa `BEGIN IMMEDIATE` y un índice único parcial para garantizar una sola reserva activa. El token de reserva impide que un worker vencido complete una solicitud nueva; se admiten renovaciones, recuperación y reintentos acotados.

El programador editorial futuro deberá invocar `encolar(..., origen="automatico", clave=...)`; el worker de producción consumirá la cola única mediante `reclamar()`, renovará la reserva mientras trabaje y finalizará con `completar(..., sha256=..., artefacto=...)` únicamente tras producir y verificar un archivo real, o con `fallar()`. No ejecutar un generador simulado contra pedidos reales. Usar destinos aislados por intento e idempotencia del almacenamiento para evitar efectos duplicados ante la caducidad de una reserva. Los ciclos de Dot no son un proceso conectado a esta base. No existe un worker periódico que reclame solicitudes reales.

La API aplica autenticación HTTP Basic del piloto y cabecera de confirmación para mutaciones. El cliente no puede definir el origen, estado, prioridad ni demás campos internos. Una clave de envío aleatoria permite reintentar sin duplicar un pedido. El HTML usa nodos de texto, no interpreta el prompt como código. El prompt no se vuelca en los eventos de auditoría, que registran referencia y transición. Mantener secreto y almacenamiento privados en el futuro despliegue; no publicar datos de solicitantes.

### Endpoints del panel

| Método | Ruta | Función |
|---|---|---|
| GET | /api/produccion | Activo, cola ordenada e historial reciente; no devuelve tokens o claves internas. |
| POST | /api/produccion/pedidos | Registra un pedido de origen manual. |
| POST | /api/produccion/{id}/cancelar | Cancela un pedido pendiente (idempotente). |

Ejemplo de cuerpo JSON para registrar un pedido:

```json
{"prompt":"Explicá el filtro de Kalman mediante un ejemplo visual.","clave":"bb5aeb4ccd9a4c17a385eff5b68acade"}
```

Las peticiones POST requieren `X-Intellecta: supervision` y autenticación del propietario. El navegador genera la clave de forma automática.

## Evidencia histórica de pruebas del prototipo

Los datos de los ensayos de cola y las capturas de pantalla son ficticios; no corresponden a pedidos reales ni a una producción temática ejecutada. El dashboard se probó en un Chromium remoto, con entrada manual real mediante el formulario, dos pedidos adelantando un automático, preservación de uno activo, recarga, pausa, reanudación, cancelación y vista móvil. No se ha desplegado un dashboard persistente expuesto por internet.
