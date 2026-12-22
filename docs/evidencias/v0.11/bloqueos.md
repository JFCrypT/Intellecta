# Evidencias y límites de v0.11

- Descarga de pesos: `curl -IL --connect-timeout 4 --max-time 8 https://huggingface.co/` devolvió `curl: (6) Could not resolve host: huggingface.co`.
- Descarga de música: `curl -IL --connect-timeout 4 --max-time 8 https://neonhusky.dev/free/` devolvió `curl: (6) Could not resolve host: neonhusky.dev`.
- No se dispone del modelo GGUF ni credenciales de otro TTS en el entorno actual. No se generó voz nueva. No se usaron voces sustitutas.
- 29 guiones presentes: 3 vigentes en renderers implementados y 26 borradores editoriales con intención visual. No equivalen a 29 renderers.
- 15 pistas candidatas, 0 descargadas y 0 aprobadas; las 10 de Neon Husky tienen origen IA declarado. No se midió su mezcla ni se comprobó su cadena de derechos.
- 0/29 videos finales aprobados. Los medios incluidos son históricos, no versiones de publicación.
- El pipeline de validación anterior conserva la cortina experimental para regresiones; no es apto para producir el lote final hasta integrar música aprobada. No desplegar.
