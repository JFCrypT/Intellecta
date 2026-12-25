# Registro de cambios

## 25/12/2026 — consistencia documental y flujo nativo

- README como presentación, AGENTS/Prompt/Decisiones como reglas activas, Estado como corte actual, Catálogos como itinerario, Bitácora como historia y Publicaciones como recibos.
- Carruseles sin música y videos con synthwave; sin Buffer. Archivo individual privado en Drive. Se conservan antecedentes completos en Git y el índice de [historial documental](HISTORIAL_DOCUMENTAL.md).
- Se cancela regularización musical de fichas ya publicadas y se reanuda CS008.

## v0.1 — reorganización del repositorio

- Se preservaron los 13 archivos del paquete inicial, con rutas reorganizadas y README/render.py adaptados.
- Se incorporó el POC original en references/.
- Las nuevas ejecuciones escriben en build/EP001/ para no modificar las evidencias originales.
- Se agregó .gitignore y pruebas de integridad del piloto.
- No se modificó el video preliminar, la simulación archivada ni el estado de cuarentena. La narración argentina permanece pendiente.

## v0.2 — producción narrada experimental

- Se ejecutó Orpheus Rioplatense en CPU remota con voz femenina provisional.
- Se generaron ocho WAV, montaje a 30 FPS, subtítulos y control de transcripción aproximado.
- Se conservaron evidencias separadas en episodes/EP001/versiones/v0.2/.
- El video permanece en cuarentena por evaluación de voz, licencias y calidad.

## v0.3 — documentación, operación e identidad masculina

- Se rehízo el README como presentación general del proyecto y su arquitectura objetivo.
- Se separó la documentación del episodio, la arquitectura y el estado operativo.
- Se fijó voz masculina rioplatense como objetivo editorial y se cambió el identificador de síntesis por defecto a male.
- Se incorporó prototipo SQLite de catálogo, eventos, cola, reservas, reintentos e idempotencia simulada.
- Se agregó dashboard privado FastAPI con pausa y pruebas de autorización.
- Se agregó workflow de validación remota manual, deshabilitado de forma predeterminada hasta acreditar protección ante cargos.
- No se desplegó infraestructura permanente ni se crearon cuentas de publicación.
- Se generó el episodio con narrador masculino, selección de tomas por ASR y nueva evidencia de montaje en episodes/EP001/versiones/v0.3/.

## v0.4 — validación audiovisual reproducible

- Workflow manual de integración audiovisual con timeout y doble confirmación presupuestaria.
- Acciones oficiales fijadas por SHA de releases comprobados mediante la API de GitHub.
- Descarga y reuso de modelos con verificación de hashes, fijación explícita del snapshot ASR, límite configurado de hilos CPU y preparación automatizada de dependencias y tipografía.
- Prueba integral de formato, texto, sincronización, duración, decodificación y hash de video; cuarentena obligatoria.
- Separación formal entre validación GitHub Actions y futuro entorno de producción recurrente; Modal identificado como candidato sin desplegar ni contratar.
- Prueba end-to-end ejecutada en entorno remoto con afinidad de dos CPU: 244 s, 53/53 palabras normalizadas, MP4 de 26,2 s; cuarentena.

## v0.5 — videos a pedido

- Cola persistente de producción separada de publicación; prioridad manual FIFO no expropiativa y reserva única.
- Formulario de prompt libre en el dashboard autenticado, próximo video, trabajo activo, cola, historial y cancelación.
- Pruebas de concurrencia, reintentos, persistencia, seguridad del API y navegación real del dashboard (datos ficticios).
- Registro de los dos workflows despachados por el administrador; resultados aún no informados.


## v0.6 — catálogo multitemático y reutilización de recursos

- Se registra la finalización exitosa de las dos validaciones GitHub, comunicada por el administrador.
- Se pospone Modal y se explicitan los límites de ChatGPT y GitHub Actions. Sin nuevas suscripciones.
- Se incorpora el episodio RC serie y un catálogo de dos modelos de animación; el pipeline común selecciona explícitamente el tema.
- Se amplía la normalización ASR para porcentajes enteros equivalentes y se conserva el bloqueo de publicación.
- Se actualizan README, documentación de infraestructura, estado y decisiones del proyecto.

## v0.7
- Revisiones científicas PID y RC/RL/RLC; música procedural, ducking, duración y nuevos casos de validación.
- Vistas previas musicales verificadas; síntesis de nuevos guiones pendiente.

## v0.8 — identidad sonora y expansión científica
- Cortina original más luminosa, 116 BPM, ducking conservado.
- Unidades explícitas en ganancias PID y guion revisado.
- EP011: Laplace, renderer y flujo de validación.
- Agenda de los siete problemas del milenio y nueva área OT.
- Narración nueva pendiente de acceso remoto a pesos.

## v0.9
- EP011: definición integral, derivadas, RC y RLC, fracciones parciales e inversa; ecuaciones renderizadas con Mathtext.
- Cortina original electro-funk 128 BPM, ducking y mezcla medida con voz histórica.
- EP021 y EP029: guiones PLC y PID en LD/ST, simulación y código didáctico.
- Workflow audiovisual exporta narración y mezcla para escucha.
- 76 pruebas superadas; voz nueva y aprobación perceptiva pendientes.

## v0.10
- Identidad musical synthwave variada; retiro editorial de las cortinas previas.
- EP011: ocho escenas con definición, ejemplo RC, álgebra, RLC y respuesta frecuencial; guion y renderer nuevos, preservando v0.9.
- Catálogo musical candidato y reglas de atribución y rotación.


## v0.10 consolidada
- Entrega única acumulativa desde v0.1 hasta v0.10; inventario audiovisual con hashes y metadatos.
- Tabla editorial unificada de 29 episodios; `audiovisuales/` excluida de Git.
- Sin cambios al motor de producción ni nuevos renders.


### v0.11 — preparación, no lanzamiento

- Estructura única `episodes/EPxxx/`, sin carpeta paralela de audiovisuales. Medios ignorados por extensión; `final/` se reserva para entregas aprobadas.
- Catálogo inicial obligatorio: 29 episodios completos. Música synthwave variada con mínimo diez pistas distintas aprobadas. Voz masculina rioplatense indispensable.
- Los 29 guiones están presentes como material editorial; tres tienen renderer vigente. No se generó ninguna nueva narración ni MP4 final. Pesos inaccesibles en esta sesión; derechos de voz y pistas, escucha y QA pendientes. No desplegar ni publicar.

## 22/12/2026 — primera operación editorial verificada

- Secuencia estricta de episodios, ocho ciclos flexibles y entregas privadas por cinco aprobados.
- Identidad oficial doble L, perfiles y publicaciones inaugurales comprobados. Buffer Free conectado a Instagram Creator y TikTok.
- EP001 aprobado con controles científicos, visuales, técnicos, perceptivos automatizados y derechos documentados; Orpheus male fijo, Newer Wave CC BY 4.0, remaster y ASR del AAC final reproducibles. PR #7–12.
- EP001 publicado en ambas redes y verificado por destino; ver `docs/PUBLICACIONES.md`. Catálogo 1/29.
- EP030 Ziegler–Nichols incorporado a pendientes; revisión integral de documentación solicitada antes de EP002, referencias activas ajustadas a producción real. Los antecedentes permanecen rotulados.
- El workflow audiovisual de validación conserva únicamente artefactos textuales (JSON/TXT); se excluyen videos, WAV y subtítulos generados, sin lanzar ejecución adicional.
- Suite de software en revisión documental: 103 pruebas, 100 pasan y 3 omitidas por medios históricos ausentes.


## 24/12/2026 — Separación del README y la bitácora

- README estable, sin registros cronológicos; se corrigieron referencias obsoletas a entregas ZIP y flujo de aprobación.
- `docs/BITACORA.md` conserva el README histórico completo como antecedente y será el registro de hitos nuevos.
- AGENTS, Prompt Maestro y decisiones especifican responsabilidades de cada documento. Sin modificaciones de software, medios ni publicaciones.
