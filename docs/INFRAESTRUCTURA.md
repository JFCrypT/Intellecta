# Infraestructura online vigente

Operar con los recursos ya autorizados, sin nuevas suscripciones, anuncios o servicios pagos. No usar el hardware ni la computadora del propietario. Ante límites de capacidad, persistir el estado y comunicar el bloqueo; no cambiar las restricciones sin autorización.

| Componente | Uso verificado | Límite operativo |
|---|---|---|
| Dot Cloud | CPU remota, Python y FFmpeg para síntesis, animación, montaje y QA de EP001. | Ejecución por trabajo; no asumir disco persistente, GPU, disponibilidad continua ni API ilimitada. Guardar puntos de recuperación autorizados. |
| Ciclos programados | Cinco ventanas flexibles diarias (Argentina): 00:30/08:30/12:30/18:30/21:30, producción/recuperación con reserva y publicación escalonada. | No son garantía de horario ni de producción desatendida de punta a punta. Evitar superposición de trabajos. |
| GitHub público | Fuente de verdad de código, documentación, evidencias textuales e instrucciones. | No subir pesos, MP4, audios, imágenes de evidencia privada, secretos o diagnósticos con datos de terceros. Los recursos de marca oficiales explícitamente autorizados son distintos de medios de producción. |
| GitHub Actions | Pruebas del software y recibos simulados. | Usar solo tras verificar gasto adicional cero. No alojar producción ni distribuir contenido. El workflow audiovisual histórico exportaba MP4/WAV/SRT; la corrección separada limita los artefactos a JSON/TXT explícitos. No se ejecutó por esta revisión; no despachar automáticamente. |
| Google Drive privado | Archivo individual de MP4 y PNG, por ID tras verificar publicación en las dos redes. | Separado de Git; verificar SHA-256, bytes, permisos y no duplicación. No ZIP rutinario. |
| Instagram, Meta Business Suite y TikTok Studio | Publicación por interfaces oficiales autorizadas; sin Buffer ni gasto. | Meta Business Suite vinculada exclusivamente a Intellecta; comprobado carrusel de 3 fotos por carga individual y publicación en Instagram. TikTok Studio publicó el carrusel homólogo y se verificó Everyone tras revisión. No hay API directa ni worker conectado en el repo. |
| SQLite / FastAPI | Cola de pedidos, simulaciones y dashboard de pruebas. | Loopback y acceso privado de prueba; no hospedado permanentemente ni conectado a un worker de render general. |
| Métricas | Consultas de Instagram Insights y TikTok Studio. | Sin pipeline estable integrado; no interpretar campos ausentes como cero ni activar analítica paga. |

[Operación vigente](OPERACION.md) explica ciclos, mecanismos de comprobación y los pasos ya utilizados. Consultar los [términos de GitHub Actions](https://docs.github.com/es/site-policy/github-terms/github-terms-for-additional-products-and-features#actions), [facturación](https://docs.github.com/en/billing/concepts/product-billing/github-actions) para sus límites vigentes, sin cambiar de plan.

## Evidencia anterior

En v0.6 se registraron los runs históricos 50910671605 y 50910877047 informados como exitosos por el administrador, sin inspección independiente de artefactos o facturación. El benchmark de v0.4 en CPU remota (244 s, 786 cuadros, 53 palabras normalizadas) pertenece a un piloto anterior, no al EP001 publicado de 66 s. No extrapolar esa prueba a un SLA, a un catálogo final o al establecimiento de métricas automatizadas.
