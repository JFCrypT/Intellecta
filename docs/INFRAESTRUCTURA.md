# Infraestructura online vigente · 22/12/2026

Operar con los recursos ya autorizados, sin nuevas suscripciones, anuncios o servicios pagos. No usar el hardware ni la computadora del propietario. Ante límites de capacidad, persistir el estado y comunicar el bloqueo; no cambiar las restricciones sin autorización.

| Componente | Uso verificado | Límite operativo |
|---|---|---|
| Dot Cloud | CPU remota, Python y FFmpeg para síntesis, animación, montaje y QA de EP001. | Ejecución por trabajo; no asumir disco persistente, GPU, disponibilidad continua ni API ilimitada. Guardar puntos de recuperación autorizados. |
| Ciclos programados | Ocho ventanas flexibles diarias (Argentina), con avance y recuperación del único episodio activo. | No son garantía de horario ni de producción desatendida de punta a punta. Evitar superposición de trabajos. |
| GitHub público | Fuente de verdad de código, documentación, evidencias textuales e instrucciones. | No subir pesos, MP4, audios, imágenes de evidencia privada, secretos o diagnósticos con datos de terceros. Los recursos de marca oficiales explícitamente autorizados son distintos de medios de producción. |
| GitHub Actions | Pruebas del software y recibos simulados. | Usar solo tras verificar gasto adicional cero. No alojar producción ni distribuir contenido. El workflow audiovisual histórico exportaba MP4/WAV/SRT; la corrección separada limita los artefactos a JSON/TXT explícitos. No se ejecutó por esta revisión; no despachar automáticamente. |
| Almacenamiento audiovisual privado | Guardar medios y QA para recuperar trabajos y entregar un ZIP por cada cinco finales; cuatro al cierre inicial. | Separado de GitHub; registrar SHA-256 y conservar respaldos autorizados sin prometer persistencia de scratch. |
| Buffer web (Free) | Cuentas oficiales conectadas; EP001 enviado una vez y verificado en [Instagram](https://www.instagram.com/reel/DhPVB3cAnew/) y [TikTok](https://www.tiktok.com/@intellecta.knowledge/video/7721999769891147028) el 22/12/2026. | El envío real opera vía web autorizada y confirmación nativa; no prueba una integración del backend ni un servicio de publicación desatendida. |
| SQLite / FastAPI | Cola de pedidos, simulaciones y dashboard de pruebas. | Loopback y acceso privado de prueba; no hospedado permanentemente ni conectado a un worker de render general. |
| Métricas | Consultas nativas y métricas disponibles en Buffer. | Telemetría limitada y sin pipeline estable verificado. No suponer que un campo ausente vale cero ni contratar analítica para completar huecos. |

[Operación vigente](OPERACION.md) explica ciclos, mecanismos de comprobación y los pasos ya utilizados. Consultar los [términos de GitHub Actions](https://docs.github.com/es/site-policy/github-terms/github-terms-for-additional-products-and-features#actions), [facturación](https://docs.github.com/en/billing/concepts/product-billing/github-actions) y [plan y condiciones de Buffer](https://support.buffer.com/en-us/articles/buffer-pricing-and-features-6pJrOPuzIt) para sus límites vigentes, sin cambiar de plan.

## Evidencia anterior

En v0.6 se registraron los runs históricos 50910671605 y 50910877047 informados como exitosos por el administrador, sin inspección independiente de artefactos o facturación. El benchmark de v0.4 en CPU remota (244 s, 786 cuadros, 53 palabras normalizadas) pertenece a un piloto anterior, no al EP001 publicado de 66 s. No extrapolar esa prueba a un SLA, a un catálogo final o al establecimiento de métricas automatizadas.
