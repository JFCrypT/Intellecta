# EP002 · Plan técnico vigente

- Guion canónico: `guion.srt`; plan visual: `escenas.json`; renderer: `src/produccion/temas/rlc.py`, con identidad compartida e imagen de perfil oficial. El catálogo `circuitos_rc_rl_rlc` apunta al mismo SRT. Los guiones históricos de `versiones/` no cambian.
- **14 frases (166 palabras normalizadas), 84 s nominales.** El montaje con voz asigna al menos 5,5 s a cada escena (mínimo total 77 s). No informar duración final ni sincronía hasta producirlo: la voz puede alargar el plan.
- Fuente y modelo: [documentación científica](../README.md). El hook compara dos valores de resistencia; el ejemplo topológico distingue componentes de estados independientes.

| Escena | Inicio nominal | En pantalla |
| --- | ---: | --- |
| 1 | 0 s | Gancho: trazas RLC de 1 Ω y 6 Ω en los mismos ejes |
| 2 | 6 s | Energía y variable de estado |
| 3 | 12 s | Capacitor y campo eléctrico |
| 4 | 18 s | Ecuación RC |
| 5 | 24 s | Constante RC |
| 6 | 30 s | Inductor y campo magnético |
| 7 | 36 s | Ecuación RL |
| 8 | 42 s | Constante RL |
| 9 | 48 s | Dos estados del RLC |
| 10 | 54 s | Ecuación de segundo orden |
| 11 | 60 s | Comparación de amortiguamiento y R crítica |
| 12 | 66 s | Orden y estados independientes |
| 13 | 72 s | Dos capacitores en paralelo con la misma tensión |
| 14 | 78 s | Resumen RC=1, RL=1 y RLC=2 |

## Evidencia técnica · 22/12/2026

Pasaron 12 pruebas dirigidas: cinco nuevas de EP002 y siete regresiones. Las respuestas RLC numéricas coinciden con soluciones analíticas independientes en ambos regímenes (error máximo menor que 10⁻⁸ V para los puntos comparados). Se generaron dos cuadros por escena en 1080 × 1920, se comprobó su marca píxel a píxel y se codificaron y decodificaron 28 muestras H.264 de 360 × 640. Ocho escenas se inspeccionaron visualmente en una plancha de contacto: títulos, ecuaciones, diagrama, logo y cartelas legibles en esas muestras. Son comprobaciones del renderer, no una exportación audiovisual de 84 s. No hubo voz, mezcla, ASR ni revisión perceptiva.

## Comandos para la etapa de voz y montaje en Dot Cloud

Ejecutar solo con los modelos remotos ya autorizados, una pista diferente de la usada en EP001 y sus derechos documentados. El directorio debe ser nuevo. No publicar ni tocar otro episodio antes del QA. Estos comandos describen la siguiente etapa; no se ejecutó síntesis ni mezcla en la revisión técnica.

```bash
SALIDA=build/ep002
MODELOS=build/voz/modelos
python -m src.voz.orpheus --pesos "$MODELOS/model.gguf" --snac "$MODELOS/snac" \
  --srt episodes/EP002/produccion/guion.srt --salida "$SALIDA/inicial" --voz male \
  --semillas 42,42,42,42,42,42,42,42,42,42,42,42,42,42
python -m src.voz.seleccion --pesos "$MODELOS/model.gguf" --snac "$MODELOS/snac" \
  --asr "$MODELOS/whisper-small" --origen "$SALIDA/inicial" \
  --salida "$SALIDA/seleccion" --intentos 5
python -m scripts.montar_ep002 --raiz "$SALIDA" --musica /ruta/pista-autorizada.mp3 \
  --sha256-musica SHA256_DOCUMENTADO --credito-musica "Título · Autor · Licencia" \
  --inicio-musica 0
python -m scripts.verificar_asr_video --video "$SALIDA/montaje/Intellecta_EP002_RC_RL_RLC_revision.mp4" \
  --plan "$SALIDA/montaje/sincronizacion.json" --modelo "$MODELOS/whisper-small" \
  --salida "$SALIDA/asr_aac_final.json"
```

Preparar la fuente Inter en el entorno si no está instalada (`INTELLECTA_FONT_DIR="$(bash scripts/preparar_fuentes.sh)"`, exportándola). El montaje verifica el hash de la pista y muestra su crédito en la última escena. La cortina de regresión genérica no sustituye a una pista documentada. Revisar ritmo, legibilidad, pronunciación de siglas y símbolos, licencia, etiqueta de síntesis, sincronización y percepción de la mezcla. Ni ASR ni un MP4 válido equivalen a aprobación.
