# Registro de cambios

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
