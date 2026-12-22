# Intellecta

**Sistema autónomo de divulgación científica, ingeniería y tecnología.**

Intellecta es una plataforma de software para investigar, diseñar, producir y distribuir videos educativos originales en español. Está orientada a estudiantes, profesionales, docentes y público general, inicialmente en Argentina y América Latina. Su propósito es explicar conceptos complejos mediante simulaciones, animaciones dinámicas y narración accesible, sin sacrificar el rigor científico.

La arquitectura está concebida para operar íntegramente en infraestructura online, sin depender de la disponibilidad de una computadora, servidor doméstico o dispositivo físico del propietario. En el piloto se trabaja con los recursos existentes de ChatGPT y el repositorio GitHub; se descartan nuevas suscripciones y no se ha elegido un runtime permanente. Los únicos destinos de publicación previstos son **Instagram Reels y TikTok**.

## Identidad visual inicial

La doble L es la primera marca oficial de Intellecta; podrá evolucionar con nuevas versiones. Los archivos originales de [perfil](assets/identidad/Intellecta_Imagen_Perfil.png) y [publicación inaugural](assets/identidad/Intellecta_Publicacion_Inaugural.png) se versionan como recursos de marca. No son videos ni evidencia de publicación. Los próximos renders de los temas actuales incorporan la imagen de perfil como marca del encabezado; los MP4 ya entregados no se modifican. Los renders y audios de episodios siguen excluidos de Git.

## Objetivos

- Automatizar el proceso editorial y audiovisual, desde la detección de oportunidades hasta la producción, publicación y análisis de resultados.
- Generar recursos originales a partir de modelos matemáticos, simulaciones físicas, diagramas y animaciones procedimentales, complementados con herramientas generativas cuando aporten valor.
- Mantener una identidad visual coherente y narración sintética **masculina rioplatense**, sin clonación de voz.
- Verificar exactitud científica, originalidad, licencias y calidad audiovisual antes de autorizar una pieza.
- Adaptar progresivamente la estrategia editorial y audiovisual mediante realimentación de métricas verificables.
- Operar con costos controlados, priorizando software abierto, servicios gratuitos y recursos ya disponibles; no activar facturación sin autorización.

## Áreas de divulgación

| Área | Temáticas |
|---|---|
| Matemáticas | Álgebra, análisis, geometría, probabilidad, cálculo numérico, ecuaciones diferenciales y problemas abiertos. |
| Sistemas de control | Modelado, estabilidad, realimentación, PID, LQR, observadores, filtros de Kalman y control avanzado. |
| Electrónica | Circuitos, señales, sensores, actuadores, comunicaciones, instrumentación y automatización. |
| Sistemas embebidos | Microcontroladores, firmware, IoT, adquisición de datos y control de sistemas físicos. |
| Ciberseguridad industrial | IT/OT, ICS, PLC, SCADA, infraestructuras críticas, seguridad funcional, segmentación y protocolos. |
| Informática | Programación, algoritmos, arquitectura, sistemas operativos, redes, criptografía y seguridad informática. |
| Inteligencia artificial | Aprendizaje automático, redes neuronales, modelos de lenguaje, agentes y aplicaciones científicas. |

## Arquitectura

El sistema se organiza como una cadena de componentes especializados, coordinados mediante estados persistentes y contratos de datos. Los adaptadores permiten sustituir motores y proveedores sin modificar la estrategia editorial ni los criterios de calidad.

```mermaid
flowchart TD
    A[Investigación y tendencias] --> B[Selección editorial]
    B --> P[Cola prioritaria de producción]
    O[Dashboard privado] --> R[Pedido manual]
    R --> P
    P --> C[Investigación y validación científica]
    C --> D[Guion y storyboard]
    D --> E[Simulación y animación]
    D --> F[Síntesis vocal rioplatense]
    E --> G[Montaje y subtítulos]
    F --> G
    G --> H{Control de calidad}
    H -->|No aprobado| I[Cuarentena]
    H -->|Aprobado| J[Cola de publicación]
    J --> K[Instagram Reels]
    J --> L[TikTok]
    K --> M[Análisis de métricas]
    L --> M
    M --> B
    N[(Persistencia e historial)] --- B
    N --- H
    N --- J
    N --- M
    O --- N
    N --- P
```

El diagrama representa la **arquitectura objetivo**, no una afirmación de que todas las integraciones estén operativas.

### Producción audiovisual

La base científica utiliza Python, NumPy y SciPy para cálculo, modelado y simulación; Pillow y FFmpeg permiten generar y montar animaciones originales. La arquitectura admite incorporar motores 2D/3D como Manim o Blender y recursos generativos sujetos a evaluación.

La voz se sintetiza en infraestructura remota a partir de un modelo de catálogo, sin grabaciones del propietario. Los videos tienen formato vertical 9:16, resolución objetivo 1080 × 1920, 30 fps, H.264/MP4, audio AAC y subtítulos sincronizados. Deben igualar o superar la referencia visual del proyecto, con controles de legibilidad móvil, dinámica física, narración y sonoridad.

### Orquestación, calidad y supervisión

Python coordina la lógica de negocio. SQLite persiste registros versionados, eventos y la cola del primer prototipo; FastAPI ofrece una interfaz privada de supervisión. El diseño incluye reintentos limitados, claves de idempotencia, recuperación de trabajos y pausa global. Los filtros críticos bloquean la publicación cuando falta evidencia.

La cola de producción unificada permite registrar pedidos manuales en el dashboard. Tienen prioridad sobre los candidatos automáticos pendientes, preservando el trabajo activo y el orden de ingreso de los demás pedidos manuales. Toda pieza solicitada debe superar los mismos controles de investigación y calidad. La conexión del worker temático general permanece pendiente.

El almacenamiento y los adaptadores de publicación real, métricas y programación recurrente se incorporarán después de validar la infraestructura online y las políticas de las plataformas. GitHub Actions se limita a la validación del software; no se utiliza como servidor permanente ni como factoría comercial recurrente.

### Realimentación editorial

La audiencia y las plataformas componen la planta de un sistema adaptativo: las métricas constituyen las observaciones, y los cambios de tema, gancho, duración, identidad visual, ritmo y horario constituyen las acciones de control. Se compararán piezas de características equivalentes, se documentarán hipótesis de mejora y se preservarán los umbrales de rigor, calidad y costo.

## Tecnologías

| Función | Componentes |
|---|---|
| Investigación y apoyo editorial | ChatGPT/Codex, fuentes científicas y técnicas autorizadas |
| Cálculo y animación | Python, NumPy, SciPy, Pillow |
| Voz experimental | Orpheus Rioplatense, llama.cpp, SNAC |
| Transcripción y montaje | Faster Whisper, FFmpeg, FFprobe |
| Persistencia y lógica de operación | SQLite, Python |
| Dashboard | FastAPI, HTML, CSS y JavaScript |
| Integración continua | GitHub Actions; dos workflows manuales completados con éxito, según el reporte del administrador |
| Publicación y métricas | Adaptadores simulados; integración real futura para Instagram y TikTok |

## Organización del repositorio

```text
Intellecta/
├── .github/workflows/        # Validaciones remotas de software y audiovisual
├── docs/                     # Arquitectura, decisiones, operación y estado
├── episodes/                 # Guiones, versiones, evidencias y medios por episodio
│   ├── EP001/                # Péndulo invertido y control PID
│   ├── EP002/                # Circuitos RC, RL y RLC
│   ├── EP011/                # Transformada de Laplace
│   ├── EP021/                # PLC y programación
│   └── EP029/                # PID en PLC
├── references/               # Referencia audiovisual (no incluida en Git)
├── scripts/                  # Preparación y automatización de entornos remotos
├── src/
│   ├── operacion/            # Persistencia, cola y dashboard
│   ├── produccion/           # Catálogo temático, montaje y validación audiovisual
│   ├── audio/                # Mezcla con ducking y catálogo synthwave (pendiente de aprobación)
│   ├── voz/                  # Síntesis, montaje y reconocimiento
│   └── render.py             # Primer motor procedural
├── tests/                    # Pruebas automatizadas
├── requirements.txt          # Producción científica y visual
├── requirements-voz.txt      # Dependencias de voz
└── requirements-operacion.txt # Supervisión y pruebas de operación
```

Cada episodio reúne su guion, recursos y versiones en `episodes/EPxxx/`. Los MP4 y audios generados permanecen en esa misma estructura local y están excluidos de Git por extensión. Los resultados finales futuros se guardarán en `episodes/EPxxx/final/`, también ignorada. Los pesos, credenciales y bases operativas se mantienen fuera de Git. El catálogo piloto exige los 29 videos completos, voz masculina rioplatense, música synthwave (mínimo diez pistas distintas aprobadas) y subtítulos sincronizados. Cada cinco videos nuevos aprobados se entrega un solo ZIP privado de medios y recursos, sin código; el catálogo inicial cierra con un último lote de cuatro. La sincronización y los formatos se describen en [Operación](docs/OPERACION.md#entregas-de-lotes-y-sincronización-local).

Una vez descargado el ZIP real, cambiá `ZIP_DESCARGADO` por su ruta absoluta. Usá `Descargas`, `Downloads` u otra carpeta solo si el archivo está ahí. Git se actualiza antes de descomprimir; si el pull falla, el ZIP no se extrae.

```bash
ZIP_DESCARGADO="/ruta/real/al/archivo-que-descargaste.zip"
test -f "$ZIP_DESCARGADO" &&
  cd "$HOME/Documents/Proyectos/Intellecta" &&
  git pull --ff-only origin main &&
  unzip -n "$ZIP_DESCARGADO" -d .
```

## Validación y ejecución

El software está destinado a entornos de cómputo **remotos autorizados**. La computadora del administrador solo se utiliza para revisión y gestión del repositorio.

En un entorno remoto con Python 3.12 y FFmpeg:

```bash
python -m pip install -r requirements.txt -r requirements-operacion.txt
python -m unittest discover -s tests -v
python -m src.operacion.piloto
```

El último comando importa la evidencia real archivada y ejecuta un escenario ficticio de integración. Nunca publica contenido ni utiliza credenciales de redes sociales. Para el flujo remoto de GitHub, la reproducción audiovisual, las dependencias de voz y el dashboard autenticado, consultar la documentación de operación.

## Documentación

- [Prompt maestro v2.1](docs/Prompt_Maestro_v2.1.md): misión, premisas y arquitectura objetivo.
- [Decisiones vigentes](docs/DECISIONES.md): criterios operativos que complementan el documento rector.
- [Arquitectura técnica](docs/ARQUITECTURA.md): componentes, datos, interfaces y límites.
- [Estado del proyecto](docs/ESTADO.md): avances verificados y bloqueos vigentes.
- [Operación remota](docs/OPERACION.md): instalación remota, validación y supervisión.
- [Infraestructura online](docs/INFRAESTRUCTURA.md): distinción entre integración continua y producción, criterios de elección y costos.
- [Estrategia de crecimiento orgánico](docs/ESTRATEGIA_CRECIMIENTO.md): hashtags y texto por plataforma, ganchos claros, medición comparable y pruebas editoriales.
- [Pedidos prioritarios](docs/PEDIDOS_PRIORITARIOS.md): prompts manuales, reglas de cola e integración del dashboard.
- [Catálogo editorial](docs/CATALOGO.md): tabla completa de 29 episodios, estados y prioridades.
- [Identidad audiovisual y duración](docs/IDENTIDAD_AUDIOVISUAL.md).
- [Agenda científica y editorial v0.8](docs/AGENDA_CIENTIFICA_v0.8.md).
- [Revisión científica de episodios](docs/REVISION_EPISODIOS_v0.7.md).
- [Identidad sonora](docs/VOZ_MASCULINA.md): selección masculina rioplatense y validación.
- [Evidencia del piloto inicial](docs/EP001_v0.1.md) y [prueba narrada histórica](docs/VOZ_ORPHEUS.md).
- [Registro de cambios](docs/CHANGELOG.md).

## Estado de desarrollo

Intellecta se encuentra en fase de prototipo funcional. Ya se han ejecutado remotamente pruebas de animación, síntesis vocal experimental, montaje y controles técnicos del primer video. El catálogo de software incluye péndulo invertido con PID, circuitos RC/RL/RLC y transformada de Laplace con ecuaciones animadas; se conservan los casos históricos. La agenda prioriza los tres anuncios matemáticos de 2026 y amplía la cobertura de los siete problemas del milenio y de ciberseguridad industrial. La identidad sonora vigente es synthwave instrumental variada, con pistas originales o de licencia comercial comprobada y voz masculina rioplatense en primer plano. Las cortinas anteriores quedan descartadas para publicación; la selección musical y las narraciones nuevas siguen pendientes. La divulgación prioriza una idea por video, ecuaciones esenciales legibles y demostraciones visuales; el desarrollo exhaustivo queda para materiales complementarios. Se incorporaron guiones de PLC y programación PID en Ladder/ST, con simulación didáctica y sin validación en hardware. La cola y la supervisión son prototipos de integración, sin publicación real. La aprobación audiovisual, los derechos de uso comercial y la infraestructura recurrente siguen siendo condiciones de lanzamiento.

No se ha activado la publicación automática de episodios, contratado servicios pagos ni activado Modal. Las tareas programadas de ChatGPT son un apoyo operativo, no un servidor permanente ni una API ilimitada. El repositorio se utiliza para desarrollo; la publicación real se habilita solo con los permisos e integraciones verificados por plataforma y los controles completos del episodio.

## Entregas y catálogo inicial

El catálogo inicial mantiene los 29 episodios como hito de producción, no como condición de publicación. Una vez verificadas y autorizadas las integraciones oficiales, cada video final aprobado se publica automáticamente en Instagram y TikTok al quedar listo o en la primera oportunidad técnica. Los estados se registran por plataforma y solo se reintenta el destino que falló, después de verificar que no se haya publicado. No hay que esperar un ZIP ni dar otro visto bueno. La producción es secuencial: trabajar en un solo episodio, corregirlo y reprocesarlo hasta que pase QA. Después, gestionar su publicación en las dos plataformas y registrar recibos o impedimentos antes de pasar al siguiente. Los ciclos no inician otro episodio si el actual no aprobó. Cada nueva decisión se versiona en las instrucciones y documentos pertinentes; se preserva el historial. Está configurado un esquema de ocho ciclos flexibles por día (Argentina, cerca de las 00:00, 03:00, 06:00, 09:00, 12:00, 15:00, 18:00 y 21:00); no está demostrada todavía la producción desatendida de punta a punta. El agente decide la aprobación rutinaria de cada pieza con evidencia científica, visual, auditiva, técnica y legal; si falla un control, corrige y vuelve a evaluar. Las entregas no esperan al catálogo completo: salen por lotes de cinco videos aprobados (cuatro en el cierre inicial). Se mantiene el resumen semanal, sin duplicar archivos ZIP.

### Estado de la preparación v0.11

Entrega parcial: 29 guiones presentes, 3 renderers vigentes y 15 pistas musicales candidatas, ninguna aprobada. No se han producido narraciones nuevas ni videos finales. Ver `docs/evidencias/v0.11/bloqueos.md`. Para actualizar desde la v0.10 consolidada, ejecutar `python3 scripts/unificar_episodios.py` una sola vez tras descomprimir. El script solo mueve archivos existentes, comprueba SHA-256 y conserva conflictos; no ejecuta inferencia ni render en la computadora del propietario.
