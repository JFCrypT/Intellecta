# Intellecta: preparación para ejecución local

**Archivo audiovisual vigente (24/12/2026, 14:14 AR):** Google Drive privado de Intellecta conectado y verificado: 10 MP4, 7 cheat sheets (50 PNG), 60/60 SHA-256, tamaño y propietario comprobados, organizados por ID y tema. Por decisión del propietario del 24/12 a las 10:13 AR, se sustituye la entrega por lotes ZIP por subida individual de cada MP4 o carrusel PNG apenas se confirme publicado en ambas plataformas. Verificar cuenta, carpeta, hash, tamaño, ausencia de duplicados y permisos privados; conservar recibo. Si falla acceso o subida, guardar el original privado y reintentar sin declarar entregado. No crear nuevos lotes ZIP por rutina. Conservar los lotes 01 y 02 históricos. Git sigue reservado para código/documentación y los IDs de Drive se guardan en privado. El usuario puede hacer `git pull --ff-only origin main` cuando quiera actualizar sus fuentes. Mantener cadencia 3+1 y resumen semanal.

**Estado al 24/12/2026.** La operación efectiva sigue en Dot Cloud, no en un servidor autónomo de GitHub ni en la computadora del propietario. Este documento separa lo comprobado de la migración futura. No sustituye el Prompt Maestro ni autoriza volver a publicar.

## Flujo actual y equivalentes locales
| Etapa | Hoy | Preparación local / pendiente |
|---|---|---|
| Investigación, guion, fuentes y hook/rehook | Coordinación Dot; estado y catálogo Git | Modelo local y orquestador por integrar; mantener contratos editoriales |
| Validación científica y simulación | Python/NumPy/SciPy, herramientas según tema; GNU Octave ejecutado para EP041 | Reusar código por episodio; pruebas matemáticas independientes |
| Fotogramas | PIL/Matplotlib, identidad y manifiestos SHA | CLI de reproducción visual con adaptadores explícitos; no inventar imágenes faltantes |
| Aprobación de fotogramas | José; aprobación registrada por versión | Gate humano; no montar ni sintetizar antes de aprobar |
| Voz | Orpheus Rioplatense 1795 male, llama.cpp CPU y SNAC local al entorno remoto | Modelos no incluidos en Git; provisionar pesos con hash y conservar metadata; no sustituir motor |
| Música | Archivo existente autorizado, documentado; Sound si disponible para nueva música | Proveedor separado y entrada de pista local autorizada; no hay generación musical en el código operativo |
| Montaje | FFmpeg + Python, WAV por toma, MP4 H264/AAC y SRT | Reusar pipelines específicos; adaptar a contratos comunes sin cambiar versiones aprobadas |
| QA | Pruebas, fuentes, reconocimiento de voz y verificaciones de audio/imagen | Requerir modelos de QA y archivos; conservar métricas y límites; no equiparar a escucha humana |
| Publicación y métricas | Buffer Free, IG y TikTok, recibos reales en Git | Adaptador real local aún no integrado; nada publica automáticamente desde scripts |
| Persistencia | Git para código/texto, Biblioteca para medios; Google Drive operativo para publicados; respaldo privado | Carpeta persistente privada, archivos finales por episodio, sin credenciales ni medios en Git |
| Orquestación y dashboard | Ciclos flexibles de Dot; dashboard y SQLite del repo son prototipos | Reutilizar cola/contrato, integrar worker temático, planificador, panel y publicación más adelante |

## Preparar entorno en Linux
No ejecutar aún en la computadora de José. La guía es para cuando autorice la migración. Desde raíz del repo:
```bash
git pull --ff-only origin main
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-operacion.txt
export INTELLECTA_FONT_DIR="$(bash scripts/preparar_fuentes.sh)"
python scripts/verificar_entorno_local.py
python -m unittest discover -s tests -v
python scripts/reproducir_preproduccion_local.py EP041
```
FFmpeg, ffprobe e Inter deben instalarse por el sistema. Si el directorio de tipografías no existe, resolver la instalación; sin sustituir fuentes silenciosamente. La versión de Pillow, Inter y Matplotlib puede afectar hashes PNG: ante discrepancia, no afirmar reproducción exacta. Ver código de cada episodio. Para voz, usar requisitos de voz y `scripts/descargar_modelos_voz.sh` (solo tras autorización de entorno/red y evaluación de disco); el script valida los archivos con SHA antes del uso. La comprobación local de presencia no garantiza integridad de los modelos.

## Contratos y organización
- `episodes/EPxxx/produccion/`: guion, fuentes, código, manifiestos, plan, aprobación, QA y recibos. Cada episodio conserva ID estable.
- `episodes/EPxxx/final/`: solo artefactos privados obtenidos/entregados, ignorados por Git.
- `cheatsheets/CSxxx/`: fuentes y evidencia textual; imágenes finales permanecen privadas.
- `build/local/EPxxx/frames/`: resultados de reproducción aislados e ignorados. El CLI nunca emite aprobación, voz, música ni publicación.
- `assets/identidad/`: archivos oficiales versionados; no deben cambiarse sin decisión.
- `src/`: componentes comunes; `scripts/`: entrypoints explícitos; `tests/`: validación; `docs/`: estado y decisiones. Las evidencias históricas ya versionadas se conservan.
- No copiar claves, sesiones, tokens, pesos ni credenciales entre máquinas.

## Prueba de migración y límites
No existe hoy un pipeline local desatendido capaz de investigar cualquier asunto, construir guion/animación y publicar por sí solo. La siguiente etapa debe sustituir exclusivamente la coordinación Dot por orquestación local, conservando artefactos, validación por versión, idempotencia, aprobación visual, publicación y reconciliación. Primero validar preproducción reproducible, luego producción de voz y montaje con archivos exactos, luego QA y finalmente adaptador de publicación en modo simulación. Activación real de publicación local solo después de validar acceso, recibos y ausencia de duplicados, con decisión expresa del propietario. Dashboard reservado hasta esa evolución.

## Evidencia de esta preparación
En instancia online limpia con Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Pillow 13.0.0, Matplotlib 3.10.8 y FFmpeg 7.1.6, el diagnóstico detectó dependencias y modelos por separado. Los renderers usan `INTELLECTA_FONT_DIR`, conservando exactamente las imágenes aprobadas. EP014 necesita recuperar, de su respaldo privado de preproducción v3, `assets/vortice_openai.png` (SHA-256 `08d1ba6421666cae5043bb836a64263630b82b03564768deb0db40a361001971`); nunca se versiona el archivo. El CLI usa el SHA de la corrección de ∇ de escena 2 documentado en su QA final, sin reescribir el manifiesto original. La reproducción de fotogramas no verifica el MP4/audio final ni implica publicación.

La regresión histórica de cortinas generadas en código queda reemplazada por pruebas de rechazo sin fuente y mezcla con una señal de prueba numérica. Las vistas previas históricas son silenciosas. La mezcla final exige una pista explícita.
