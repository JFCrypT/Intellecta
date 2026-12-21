# Estado de Intellecta · v0.3

Fecha: 21/12/2026. Estado: prototipo, publicación real deshabilitada.

| Área | Estado comprobado |
|---|---|
| Repositorio | Paquetes de implementación v0.1 y v0.2 entregados; no se inspeccionó el GitHub privado. |
| Motor audiovisual | Render remoto del primer episodio, MP4 1080 × 1920, 30 fps, síntesis de voz experimental y subtítulos. |
| Identidad sonora | Por decisión del propietario, masculina rioplatense; la muestra femenina anterior queda descartada como voz de publicación. |
| Calidad y licencia | Acento, naturalidad, licencia comercial, umbral visual y prueba móvil pendientes. |
| Persistencia y cola | Implementadas y probadas en SQLite con dos plataformas simuladas, bloqueo de contenido real, expiración de reservas y reintentos. |
| Dashboard | Implementado y probado con autenticación, consulta de datos y pausa; no desplegado permanentemente. |
| GitHub Actions | Workflow manual preparado; no ejecutado en GitHub. Su activación depende de confirmar límite efectivo de cero gasto adicional. |
| Producción recurrente | No desplegada; almacenamiento durable, orquestación de producción general y selección de runtime pendientes. |
| Catálogo, publicación y métricas | Pendientes; sin correo, cuentas ni integraciones reales. |

El caso DEMO utiliza filtros ficticios y produce identificadores simulados. Los estados del episodio real no se modifican por la simulación. Los informes originales se conservan en episodes/. No habilitar publicación hasta aprobar todos los filtros.

## Próximos hitos

- Aprobar narrador masculino rioplatense y derechos de uso.
- Probar el flujo de validación en GitHub, comprobar capacidad de cómputo y almacenamiento remoto para trabajo recurrente.
- Generalizar el pipeline audiovisual y crear catálogo piloto de diez piezas.
- Completar cola de producción, almacenamiento y dashboard privado desplegado.
- Finalizar marca, correo y cuentas solo al llegar a la etapa autorizada; después validar publicación y métricas reales.

### Evidencia nueva de v0.3

- Narración condicionada con `male`, ocho frases; las 53 palabras normalizadas coinciden con el reconocimiento ASR de las tomas finalmente seleccionadas.
- MP4 final nuevo: 1080 × 1920, 30 FPS, 757 fotogramas, 25,23 s, H.264/AAC; decodificación completa verificada. Estado: cuarentena.
- Pruebas de backend y controles del dashboard ejecutados con éxito. No se completó la comprobación visual interactiva porque Chromium no tiene el ejecutable interno disponible en el entorno remoto. No se afirma una prueba de frontend en navegador.
- El test doble de la cola dejó exactamente dos recibos ficticios; ambas versiones reales del episodio permanecen en cuarentena.
- Se comprobó la resolución de las dependencias declaradas mediante pip dry-run, no se ejecutó el workflow de GitHub.

### v0.4 — validación reproducible del software

- El nuevo workflow end-to-end prueba el caso EP001; no realiza publicación. Se ha comprobado sintácticamente con actionlint 1.7.12, pero no se ha ejecutado aún en GitHub por falta de autenticación en el entorno remoto de ChatGPT. El propietario ejecutará el workflow con su sesión CLI, luego de confirmar la protección de gasto.
- Modal se evalúa para el runtime recurrente, separado de GitHub Actions. No hay cuenta, gasto ni despliegue de Modal confirmado.
- La preferencia sonora continúa siendo masculina rioplatense; no se modifica el umbral de calidad ni se libera el episodio de cuarentena.
- Se ejecutó efectivamente el nuevo script completo en infraestructura remota de ChatGPT con afinidad de dos CPU; 244 s, pesos ya descargados y comprobados, sin costo adicional comprometido. Se obtuvieron 786 cuadros (26,2 s), 53 palabras normalizadas sin ediciones y decodificación correcta. La prueba no incluye descarga, instalación ni medición de consumo real en proveedores externos. Las dependencias efectivamente usadas están en docs/evidencias/v0.4/entorno.json y pueden diferir de una instalación nueva.
- 41 pruebas automatizadas superadas con medios presentes, incluida validación integral de evidencia y rechazo de alteración del guion. El estado de publicación sigue siendo cuarentena.

### v0.5 — pedidos prioritarios

- El administrador informó que los commits v0.3 (`b1f0cd8`) y v0.4 (`4524ffe`) se enviaron a GitHub, y que ambos workflows fueron despachados: validación corta run `50910671605`, validación audiovisual run `50910877047`. En la salida aportada figuraban en curso; no se conoce aún su conclusión.
- Se agregó formulario de prompts manuales, prioridad estricta no expropiativa, FIFO, cancelación de pendientes, idempotencia de envío, reserva única y recuperación. La cola editorial futura y los pedidos manuales comparten el mismo contrato.
- Se verificó la interfaz en Chromium remoto de escritorio y móvil con datos ficticios. Ingreso de pedidos, prioridad, recarga, pausa/reanudación y cancelación correctos.
- El worker temático recurrente aún no está conectado y el dashboard no se ha desplegado de manera permanente. No se declara generación automática desde prompts reales ni publicación real.
- 55 pruebas automatizadas superadas con los medios archivados presentes; 14 nuevas pruebas centradas en pedidos prioritarios.
