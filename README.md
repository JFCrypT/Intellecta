# Intellecta

**Sistema autónomo de divulgación científica, ingeniería, matemáticas y tecnología.**

Intellecta investiga, diseña, produce y distribuye videos educativos originales y cheat sheets en español rioplatense. Está orientado a estudiantes, profesionales, docentes y personas curiosas. Combina modelos matemáticos y físicos, simulaciones, animaciones y explicaciones accesibles, sin sacrificar rigor científico.

**Canales oficiales:** [Instagram](https://www.instagram.com/intellecta.knowledge/) · [TikTok](https://www.tiktok.com/@intellecta.knowledge) (`@intellecta.knowledge`).

## Objetivos

- Divulgar ciencia y tecnología mediante contenidos originales, rigurosos y comprensibles.
- Automatizar el proceso editorial y audiovisual con investigación, validación, corrección y publicación en lazo cerrado.
- Mantener coherencia visual y sonora, y mejorar la estrategia a partir de métricas reales de retención, alcance, guardados y compartidos.
- Operar online sin servicios pagos ni depender del equipo del propietario; preparar la transición futura a modelos y ejecución locales.

## Áreas de divulgación

| Área | Temáticas |
|---|---|
| Matemáticas | Álgebra, análisis, geometría, probabilidad, cálculo numérico, ecuaciones diferenciales y problemas abiertos. |
| Sistemas de control | Modelado, estabilidad, realimentación, PID, sintonización, LQR, observadores, Kalman y control avanzado. |
| Electrónica y comunicaciones | Circuitos, señales, filtros, instrumentación, sensores y actuadores. |
| Automatización y sistemas embebidos | PLC, Ladder, ST, microcontroladores, firmware, IoT y procesos industriales. |
| Ciberseguridad | IT/OT, ICS, SCADA, seguridad industrial, redes y criptografía. |
| Informática e inteligencia artificial | Programación, algoritmos, arquitectura, sistemas operativos, redes neuronales, LLM y agentes. |

## Identidad y formatos

- **Videos:** animaciones y simulaciones originales, subtítulos, narración masculina rioplatense Orpheus 1795 (`male`) y grabaciones synthwave instrumentales existentes y variadas, con derechos verificados; portada del primer fotograma exacto. Duración habitual de 60–90 s; hasta 120 s solo con justificación.
- **Cheat sheets:** carruseles gráficos de fórmulas, tablas, circuitos y procedimientos para consulta rápida. Complementan, no repiten, los videos. Se publican sin música para conservar formato de fotos y automatización en ambas redes.
- **Distribución:** Instagram y TikTok son espejos de contenido. Los videos mantienen música synthwave autorizada y variada; los carruseles de imágenes permanecen sin audio. Publicación nativa, sin dependencia de Buffer. Consultar [operación](docs/OPERACION.md) para el estado y el procedimiento.
- **Cadencia:** tres videos y una ficha, salvo excepciones expresamente indicadas por el propietario.
- **Marca:** isotipo de doble L. Los [recursos oficiales de identidad](assets/identidad/) se versionan; pueden evolucionar según indicaciones del propietario.

## Arquitectura y flujo de trabajo

```mermaid
flowchart TD
    A[Investigación y tendencias] --> B[Catálogo y prioridades]
    B --> C[Guion, modelos y fotogramas de una pieza]
    C --> D{Aprobación visual del propietario}
    D -->|Corregir| C
    D -->|Aprobado| E[Producción y montaje]
    E --> F{QA autónomo}
    F -->|Corregir| E
    F -->|Aprobado| G[Publicación en ambas redes]
    G --> H[Verificación de publicación]
    H --> I[Archivo privado individual en Drive]
    H --> J[Métricas y aprendizaje]
    I --> B
    J --> B
```

El control de calidad verifica bibliografía, cálculos, material de estudio cuando corresponda, consistencia de guion y fotogramas, audio, subtítulos, calidad técnica, derechos y atribuciones. No se declara una prueba o publicación completada sin evidencia. La aprobación visual previa es obligatoria; una vez obtenida, el agente corrige, valida y publica autónomamente, con reserva de piezas aprobadas en QA y publicación escalonada según el [calendario](docs/CALENDARIO_PUBLICACION.md).

| Componente | Tecnología y alcance |
|---|---|
| Orquestación | Dot de ChatGPT, ciclos recurrentes y cómputo remoto Dot Cloud; Codex Cloud si hace falta. |
| Modelos y animación | Python, NumPy, SciPy, Pillow y Mathtext; renderizadores por tema. |
| Narración y validación de voz | Orpheus Rioplatense 1795 GGUF, llama.cpp, SNAC y faster-whisper. |
| Audio y video | FFmpeg; mezcla, ducking, exportación MP4 y verificación reproducible. |
| Versionado y pruebas | GitHub y GitHub Actions para validar código y documentación, no para producción continua. |
| Distribución | Publicación autónoma mediante interfaces nativas de Instagram y TikTok Studio en navegador cloud autorizado; sin dependencia de Buffer. |
| Archivo audiovisual | Google Drive privado de Intellecta, por pieza e ID, una vez verificada la publicación en ambas redes. |
| Dashboard | Prototipo FastAPI/SQLite reservado para la futura migración local; sin servicio desplegado. |

## Organización del repositorio

```text
Intellecta/
├── .github/workflows/     # Integración continua y validación
├── assets/identidad/      # Identidad visual versionada
├── docs/                  # Documentación técnica, dirección y registros
├── episodes/              # Fuentes, modelos, guiones y QA por video
├── cheatsheets/           # Fuentes, modelos y QA por ficha
├── scripts/               # Herramientas reproducibles de producción y validación
├── src/                   # Módulos de operación, producción, audio y voz
├── tests/                 # Pruebas automatizadas
├── requirements.txt
├── requirements-voz.txt
└── requirements-operacion.txt
```

Git conserva código, documentación, fuentes ligeras, evidencia textual y recursos de marca. Los productos audiovisuales de episodios, modelos, bases de datos, cachés, credenciales y archivos privados quedan fuera de Git. Las publicaciones y sus respaldos se verifican antes de declararse completados. Los lotes ZIP anteriores son históricos; las nuevas entregas se realizan por pieza en Drive.

## Verificación del software

En infraestructura remota autorizada, con Python 3.12, FFmpeg y las fuentes definidas por el proyecto:

```bash
python -m pip install -r requirements.txt -r requirements-operacion.txt
export INTELLECTA_FONT_DIR="$(bash scripts/preparar_fuentes.sh)"
python -m unittest discover -s tests -v
python -m src.operacion.piloto
```

El piloto es una simulación: no realiza publicaciones reales. Consultar [operación](docs/OPERACION.md) para los procedimientos efectivos y [migración local](docs/MIGRACION_LOCAL.md) para dependencias, reproducción y pasos pendientes de transición. El flujo de producción permanece online.

## Documentación

| Documento | Propósito |
|---|---|
| [AGENTS.md](AGENTS.md) y [Prompt Maestro](docs/Intellecta_Prompt_Maestro_v3.0.md) | Dirección, reglas y mandato operativo. |
| [Arquitectura](docs/ARQUITECTURA.md) · [Infraestructura](docs/INFRAESTRUCTURA.md) · [Operación](docs/OPERACION.md) | Diseño técnico y procedimientos reproducibles. |
| [Catálogo de videos](docs/CATALOGO.md) · [Catálogo de cheat sheets](docs/CATALOGO_CHEATSHEETS.md) | Itinerario, prioridades y fichas. |
| [Estado](docs/ESTADO.md) | Situación vigente, pieza activa y próximos hitos. |
| [Bitácora](docs/BITACORA.md) · [Historial documental](docs/HISTORIAL_DOCUMENTAL.md) | Historia de ejecución y versiones anteriores; no contiene reglas activas. |
| [Decisiones](docs/DECISIONES.md) · [Changelog](docs/CHANGELOG.md) | Decisiones del propietario y evolución del software. |
| [Publicaciones](docs/PUBLICACIONES.md) · [Estrategia de crecimiento](docs/ESTRATEGIA_CRECIMIENTO.md) | Recibos verificados, estrategia y medición. |
| [Identidad audiovisual](docs/IDENTIDAD_AUDIOVISUAL.md) · [Voz](docs/VOZ_MASCULINA.md) · [Orpheus](docs/VOZ_ORPHEUS.md) · [Música](docs/MUSICA_SYNTHWAVE.md) · [Créditos](CREDITOS.md) | Criterios audiovisuales, fuentes, licencias y atribuciones. |
| [Migración local](docs/MIGRACION_LOCAL.md) | Preparación del sistema para su futura ejecución local. |
| [Pedidos prioritarios](docs/PEDIDOS_PRIORITARIOS.md) · [Agenda científica](docs/AGENDA_CIENTIFICA_v0.8.md) | Investigación y planificación editorial. |

El criterio para mantener el README es estable: presenta el proyecto, sus capacidades, arquitectura y navegación; el historial operativo y sus cifras pertenecen a la bitácora y al estado, no a esta portada.
