# Estado actual de Intellecta · 22/12/2026

- **Catálogo inicial:** 0 de 29 piezas aprobadas para publicar. La revisión privada con marca de EP001 pasó la inspección de las 12 escenas y la decodificación de los 1.980 cuadros (66 s, 1080 × 1920, 30 fps). El AAC no cambió respecto a la revisión previa; ASR 111/111. La revisión pública de derechos de Orpheus Rioplatense 1795 `male` encontró compatible el uso comercial condicionado; el acceso autenticado de Canopy no se verificó independientemente. Sigue en cuarentena: faltan la evaluación perceptiva de acento, pronunciación, naturalidad y mezcla final. Ver [evidencia EP001](../episodes/EP001/produccion/QA_MARCA_REVISION.md). La [nueva revisión privada con Newer Wave](../episodes/EP001/produccion/QA_NEWER_WAVE.md) pasó controles de archivo, crédito y niveles de mezcla; el ASR del AAC final mostró WER 1,80 % por una sola separación de palabra, con contenido normalizado coincidente en las 12 escenas. Falta completar la evaluación auditiva. Sin medios en GitHub.
- **Continuidad:** se verificó la configuración de ocho ciclos flexibles diarios, cerca de las 00:00, 03:00, 06:00, 09:00, 12:00, 15:00, 18:00 y 21:00 de Argentina. Al verificar el cambio, el siguiente turno previsto era el 22/12 cerca de las 03:00. La configuración no acredita todavía una corrida de esta cadencia ni producción desatendida completa. Siguiente ciclo: continuar EP001, con foco en voz, derechos y QA. No retomar EP002 antes de aprobar EP001 y dejar registrada la gestión de sus destinos; se conserva lo preparado históricamente, sin integrarlo en este cambio.
- **Entregas y QA:** política vigente de ZIP privado por cada cinco nuevos finales aprobados y un remanente de cuatro al cerrar los primeros 29; el resumen semanal no duplicará los paquetes. El agente decide el QA rutinario con evidencia y reprocesa fallos, sin pedir una aprobación por video. Todavía no se ha entregado un lote definitivo.
- **Repositorio y validación:** GitHub informó que el repositorio es público. En la copia cloud, 78 pruebas pasaron y 3 se omitieron por medios históricos no disponibles. La operación simulada se ejecutó dos veces y mantuvo dos recibos simulados sin habilitar publicación real.
- **Despliegue:** el dashboard sigue siendo un prototipo sin hosting permanente. No se verificaron integraciones operativas para publicar episodios ni métricas reales. La regla vigente es publicar automáticamente cada final aprobado en los destinos oficiales verificados, sin esperar el catálogo ni el ZIP; la regla no demuestra que ya funcione.

## Historial de validación

### Estado de Intellecta · v0.10 consolidada

Fecha: 21/12/2026. Estado: prototipo, publicación real deshabilitada.

| Área | Estado comprobado |
|---|---|
| Repositorio | Commit v0.5 `0ab05fa` en main según salida CLI del propietario; sin acceso directo de escritura al repositorio privado. |
| Motor audiovisual | Render remoto del primer episodio, MP4 1080 × 1920, 30 fps, síntesis de voz experimental y subtítulos. |
| Identidad sonora | Por decisión del propietario, masculina rioplatense; la muestra femenina anterior queda descartada como voz de publicación. |
| Calidad y licencia | Acento, naturalidad, licencia comercial, umbral visual y prueba móvil pendientes. |
| Persistencia y cola | Implementadas y probadas en SQLite con dos plataformas simuladas, bloqueo de contenido real, expiración de reservas y reintentos. |
| Dashboard | Implementado y probado con autenticación, consulta de datos y pausa; no desplegado permanentemente. |
| GitHub Actions | Dos workflows manuales completados con conclusión success, según salida CLI del propietario. No implica que se hayan aprobado licencias, costo real ni artefactos descargados. |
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
- Modal se evaluó históricamente como candidato separado de GitHub Actions. Decisión v0.6: posponerlo; sin cuenta, gasto ni despliegue.
- La preferencia sonora continúa siendo masculina rioplatense; no se modifica el umbral de calidad ni se libera el episodio de cuarentena.
- Se ejecutó efectivamente el nuevo script completo en infraestructura remota de ChatGPT con afinidad de dos CPU; 244 s, pesos ya descargados y comprobados, sin costo adicional comprometido. Se obtuvieron 786 cuadros (26,2 s), 53 palabras normalizadas sin ediciones y decodificación correcta. La prueba no incluye descarga, instalación ni medición de consumo real en proveedores externos. Las dependencias efectivamente usadas están en docs/evidencias/v0.4/entorno.json y pueden diferir de una instalación nueva.
- 41 pruebas automatizadas superadas con medios presentes, incluida validación integral de evidencia y rechazo de alteración del guion. El estado de publicación sigue siendo cuarentena.

### v0.5 — pedidos prioritarios

- El administrador informó que los commits v0.3 (`b1f0cd8`) y v0.4 (`4524ffe`) se enviaron a GitHub, y que ambos workflows fueron despachados: validación corta run `50910671605`, validación audiovisual run `50910877047`. En la salida aportada figuraban en curso; no se conoce aún su conclusión.
- Se agregó formulario de prompts manuales, prioridad estricta no expropiativa, FIFO, cancelación de pendientes, idempotencia de envío, reserva única y recuperación. La cola editorial futura y los pedidos manuales comparten el mismo contrato.
- Se verificó la interfaz en Chromium remoto de escritorio y móvil con datos ficticios. Ingreso de pedidos, prioridad, recarga, pausa/reanudación y cancelación correctos.
- El worker temático recurrente aún no está conectado y el dashboard no se ha desplegado de manera permanente. No se declara generación automática desde prompts reales ni publicación real.
- 55 pruebas automatizadas superadas con los medios archivados presentes; 14 nuevas pruebas centradas en pedidos prioritarios.


### v0.6 — catálogo multitemático y política de infraestructura

- Decisión del administrador: evitar nuevas suscripciones. ChatGPT y GitHub existentes son los recursos de partida; no hay cuenta ni despliegue de Modal. Tampoco se crearán correo o redes en esta etapa.
- El propietario confirmó mediante `gh run view` que ambas ejecuciones de integración `50910671605` y `50910877047` concluyeron con `status=completed` y `conclusion=success`. Se registra su reporte, sin afirmar acceso directo a los artefactos ni a la facturación.
- GitHub Actions queda limitado a validar el software. No se utilizarán runners como servidor o aplicación serverless recurrente. La infraestructura persistente aún no está acreditada; la autonomía total es objetivo, no estado actual.
- Se incorpora un catálogo explícito de dos temas y un pipeline común de síntesis, selección, montaje y verificación. Esto no es un generador de temas arbitrarios: un tema no implementado se rechaza sin producir un sustituto.
- Se incorpora animación original RC serie, comparación de resistencia, tensión y corriente calculadas y subtítulos sincronizados. La normalización ASR reconoce porcentajes enteros escritos como cifras o palabras sin igualar cantidades distintas.
- El dashboard conserva la prioridad de pedidos manuales; la conexión con investigación y generación de guiones arbitrarios permanece pendiente.

**Evidencia EP002:** montaje remoto ejecutado con tomas sintetizadas, algunas reutilizadas del primer intento y otras regeneradas tras revisión del guion; 29,5667 s, 887 fotogramas, 1080 × 1920, 30 fps, H.264/AAC. Formato, sincronización y decodificación correctos. ASR: 2 ediciones/80 palabras (2,5%); una de ellas es «cinco» frente a «5», otra «tensión» frente a «atención». No se declara aprobada la voz, el acento, la licencia ni el umbral visual. MP4 en cuarentena. Se superaron 60 pruebas de software con medios históricos presentes, y actionlint validó ambos workflows. El nuevo caso RC en GitHub aún no se ha ejecutado.

### v0.7
67 pruebas de software superadas. Vistas previas EP001 PID (72 s) y EP002 RC/RL/RLC (84 s) renderizadas y decodificadas, sin narración nueva por falta de acceso a los pesos. Mezcla probada con voz histórica; no aprobación perceptiva. Validación GitHub de las revisiones pendiente. Ver docs/evidencias/v0.7 y REVISION_EPISODIOS_v0.7.md.

### v0.8
Cortina original a 116 BPM y mezcla con voz masculina histórica; no evaluación perceptiva. Se corrigieron etiquetas PID (N/rad, N/(rad·s), N·s/rad); las fuerzas siguen en N. Se implementó EP011 Laplace y se añadió agenda matemática y OT. El entorno remoto no resuelve huggingface.co (curl error 6) y no dispone de pesos; no se generó voz nueva. Validación GitHub de los guiones nuevos pendiente. No se afirma aprobación audiovisual ni publicación.

Evidencia v0.8: 72 pruebas superadas con archivos históricos presentes. Tres vistas previas renderizadas y decodificadas (EP001 y EP011: 72 s, EP002: 84 s), sin nueva voz, 1080×1920, 30 fps codificados (15 cuadros distintos/s). El montaje narrado real usa 30 cuadros distintos/s. Ver docs/evidencias/v0.8. No se modificaron las evidencias v0.7.

### v0.9
76 pruebas automatizadas superadas en el entorno remoto con árbol histórico reconstruido. EP011 revisado con 14 escenas y ecuaciones Mathtext; vista previa de 84 s decodificada. Música electro-funk a 128 BPM, muestra con voz histórica; diferencia RMS activa 21,74 dB. EP021 y EP029: guiones, ejemplo ST y simulación de horno, sin compilación de PLC ni video. El entorno no resuelve huggingface.co; no hay nueva voz. El workflow remoto existente incorpora pistas de voz y mezcla como artefactos de validación para revisión. Falta ejecutar en GitHub con los guiones nuevos, comprobar ASR, acento, licencia y calidad audiovisual. No hay despliegue productivo recurrente.

### v0.10
EP011: guion y renderer simplificados a ocho escenas; no se generó MP4 nuevo. Música synthwave: tres candidatos CC BY 4.0 documentados, no descargados ni escuchados. El motor musical anterior sigue siendo solo una herramienta de validación histórica, no una cortina aprobada. Voz nueva, mezcla definitiva, infraestructura recurrente y publicación siguen pendientes.


### v0.10 consolidada
Catálogo completo de 29 episodios, ninguno aprobado. Se archivan todos los videos recuperados y las muestras disponibles por episodio y versión. No se generaron nuevas voces ni nuevos renders. EP011 v0.10 solo dispone de guion y storyboard. El empaquetado no implica aprobación científica ni audiovisual.


### v0.11 — preparación, no lanzamiento

- Estructura única `episodes/EPxxx/`, sin carpeta paralela de audiovisuales. Medios ignorados por extensión; `final/` se reserva para entregas aprobadas.
- Catálogo inicial obligatorio: 29 episodios completos. Música synthwave variada con mínimo diez pistas distintas aprobadas. Voz masculina rioplatense indispensable.
- Los 29 guiones están presentes como material editorial; tres tienen renderer vigente. No se generó ninguna nueva narración ni MP4 final. Pesos inaccesibles en esta sesión; derechos de voz y pistas, escucha y QA pendientes. No desplegar ni publicar.
