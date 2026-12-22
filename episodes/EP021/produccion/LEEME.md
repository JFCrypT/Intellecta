# EP021 · PLC: qué es y cómo se programa

Simulación de banco didáctico; no hay equipo físico, compilación ni certificación. El orden Leer→Ejecutar→Actualizar es un modelo convencional simplificado; no incluye comunicaciones, interrupciones, E/S inmediatas, filtrado ni peculiaridades de tareas o buses.

El ejemplo no enclava: `Luz := Pulsador AND Permiso;` con tres variables BOOL. Los contactos Ladder habilitan el trayecto lógico cuando sus bits son verdaderos; no son un diagrama de cableado. La bobina ordinaria escribe también cuando el resultado es falso. La liberación entre lecturas no cambia la copia hasta la siguiente lectura. La lámpara es un indicador, no una función de seguridad.

[IEC 61131-3:2025 (LD y ST)](https://webstore.iec.ch/en/publication/68533) · [AutomationDirect, PLC Scan Fundamentals](https://www.automationdirect.com/library/article/plc-scan-fundamentals?category=programmable-control) · [Manual del fabricante: ejemplo Ladder con luz](https://www.automationdirect.com/clickplcs/clickplus/getting-started/programming).

## Plan visual

1. Flujo de señal en el banco.
2. CPU, entradas y salida.
3. Pulsador y permiso separados.
4. Lectura/copia de entradas.
5. Resaltado sucesivo de lectura, programa y salida.
6. Ladder y propagación de condición.
7. Bobina y lámpara con dos condiciones verdaderas.
8. El pulsador cambia antes que la copia y la salida.
9. Línea de Structured Text en primer plano.
10. Equivalencia Ladder/ST.
11. Límite por equipo y configuración; no es una función de seguridad.
12. Tabla de verdad y crédito musical.

Guion canónico: `guion.srt`, 12 escenas × 6 s (72 s nominales). La sincronización montada depende de la voz. Las tomas seleccionadas van en `$SALIDA/seleccion`.

```bash
python -m scripts.montar_ep021 --raiz "$SALIDA" --musica "$PISTA" --sha256-musica "$SHA_PISTA" --credito-musica "$CREDITO" --fuente-musica "$FUENTE" --licencia-musica "$LICENCIA" --inicio-musica "$OFFSET"
python -m scripts.verificar_asr_video --video "$SALIDA/montaje/Intellecta_EP021_PLC_revision.mp4" --plan "$SALIDA/montaje/sincronizacion.json" --modelo "$MODELO_WHISPER" --salida "$SALIDA/asr_aac_final.json"
```

Usar Orpheus Rioplatense 1795 y pista distinta a EP001 con licencia y crédito verificados. Validar legibilidad, sincronización, QA perceptiva sobre el audio real, ASR, decodificación, fuentes y derechos. El montaje de revisión no implica aprobación ni publicación. No subir medios a GitHub.
