# EP021 · PLC: qué es y cómo se programa

Simulación de un banco didáctico de llenado de agua; no hay equipo físico, compilación ni certificación. El orden Leer → Ejecutar → Actualizar es un modelo convencional simplificado; no incluye comunicaciones, interrupciones, E/S inmediatas, filtrado ni peculiaridades de tareas o buses. El dibujo solo representa el flujo de señales, no un plano de conexiones para instalación real.

- DI0: `NivelBajo`, verdadero cuando el agua está por debajo del mínimo.
- DI1: `NivelAlto`, verdadero cuando llega al máximo o lo supera.
- DO0: `Valvula`, orden lógica de abrir la electroválvula normalmente cerrada del modelo.

Llenado autónomo con histéresis, sin pulsador: `Valvula := NOT NivelAlto AND (NivelBajo OR Valvula);`. Las tres variables son BOOL; a la derecha, `Valvula` es el estado retenido antes de esta evaluación. En Ladder, el contacto lógico normalmente cerrado de `NivelAlto` corta antes de dos ramas en paralelo: `NivelBajo` y contacto de auto-mantenimiento `Valvula`. Es una bobina ordinaria que también escribe falso. La operación es equivalente en Ladder y ST. El contacto lógico NC no describe el cableado físico del sensor.

Los tres niveles físicos válidos son bajo `(1,0)`, entre sensores `(0,0)` y alto `(0,1)`. Entre sensores, una válvula abierta permanece abierta y una cerrada permanece cerrada. El caso `(1,1)` no es una altura real y no aparece como fila; la ecuación da prioridad al alto aun ante esa discrepancia lógica. Se ilustra el retardo del scan al llegar al sensor alto: primero cae la orden calculada y después se actualiza la salida física. El movimiento del agua es ilustrativo y las escenas pueden mostrar condiciones distintas del banco. No se modela vaciado ni dinámica hidráulica real y el ejemplo no es un sistema de seguridad ni un diseño para instalación real.

[IEC 61131-3:2025 (LD y ST)](https://webstore.iec.ch/en/publication/68533) · [AutomationDirect, PLC Scan Fundamentals](https://www.automationdirect.com/library/article/plc-scan-fundamentals?category=programmable-control) · [Ejemplo de programación Ladder del fabricante](https://www.automationdirect.com/clickplcs/clickplus/getting-started/programming) (referencia de lenguaje, no fuente del caso ni hardware de la animación).

## Plan visual

1. Entradas, PLC y válvula de un tanque.
2. PLC genérico, CPU, riel DIN, DI/DO y PWR/RUN/ERR.
3. Sensores de mínimo y máximo; sin mando humano.
4. El agua está por debajo del mínimo antes de que se actualice la copia.
5. Lectura, programa y salida física.
6. Contacto de corte, arranque y rama en paralelo de auto-mantenimiento.
7. Entre sensores, el chorro permanece activo si la válvula estaba abierta.
8. Al llegar arriba, cambia DI1; el cierre llega al actualizar DO0.
9. La misma regla en ST con estado anterior.
10. Equivalencia Ladder/ST.
11. Alcance didáctico, no función de seguridad.
12. Tres niveles físicos y dos estados previos posibles en el nivel intermedio; crédito musical.

## Aprobación visual · 22/12/2026, 03:34 (Argentina)

José respondió «de acuerdo» al conjunto de cuatro vistas del PLC y tanque automático **sin pulsador**. El visto bueno corresponde al diseño del commit `c8ae7103dc86d5e25fcc484b67338f3f8c4673c1`, no a la narración, MP4, derechos, QA final ni publicación. Se conservaron 12 escenas y sus códigos de tiempo; el texto se corrigió en las tomas 3, 6, 7, 8, 9 y 12. Las tomas 1, 2, 4, 5, 10 y 11 no cambiaron. Continuar la regeneración de las tomas correspondientes al guion vigente; no volver a producir variantes descartadas.

- SHA-256 del SRT: `9b0c107e379117b093f0fb303de3ba1eba12f8172e696cf86f038c2181d28733`.
- SHA-256 del renderer: `3fc3072572d95a04fa7bb9ded6fa9707499d10977df47cf82ed0209aed445a61`.
- Evidencia privada compartida: PLC y sensores, Ladder y memoria, máximo y cierre, ST. Los fotogramas no se versionan en GitHub.

Guion canónico: `guion.srt`, 12 escenas × 6 s (72 s nominales). La sincronización montada depende de la voz. Las tomas seleccionadas van en `$SALIDA/seleccion`.

```bash
python -m scripts.montar_ep021 --raiz "$SALIDA" --musica "$PISTA" --sha256-musica "$SHA_PISTA" --credito-musica "$CREDITO" --fuente-musica "$FUENTE" --licencia-musica "$LICENCIA" --inicio-musica "$OFFSET"
python -m scripts.verificar_asr_video --video "$SALIDA/montaje/Intellecta_EP021_PLC_revision.mp4" --plan "$SALIDA/montaje/sincronizacion.json" --modelo "$MODELO_WHISPER" --salida "$SALIDA/asr_aac_final.json"
```

Usar Orpheus Rioplatense 1795 y pista distinta a EP001 con licencia y crédito verificados. Validar legibilidad, sincronización, QA perceptiva sobre el audio real, ASR, decodificación, fuentes y derechos. Las vistas previas corresponden al renderer, no a un corte final aprobado. No subir medios a GitHub.

## Conformidad con el corte de revisión · 22/12/2026, 04:27 (Argentina)

El propietario expresó conformidad con la dirección del corte privado de revisión de EP021 (73 s, SHA-256 `6e0a27e2b24088caa9b6d2f536dd111386f15245708faa0a0781f4b4de5dab48`). Autorizó corregir autónomamente lo necesario según sus criterios y publicar el corte definitivo en Instagram y TikTok una vez superados los controles vigentes, sin otra confirmación rutinaria. Esta conformidad no aprueba por sí sola el audio, el QA técnico, los derechos ni el corte definitivo; tampoco confirma publicación.

## Corte final y verificación en redes · 22/12/2026, 04:58 (Argentina)

Corte de **73,50 s** aprobado y confirmado en [Instagram](https://www.instagram.com/reel/DhPkRKoPxt7/) y [TikTok](https://www.tiktok.com/@intellecta.knowledge/video/7722034055000198401). El [QA final](QA_FINAL_EP021.md) identifica el MP4 exacto y sus límites; los [recibos](PUBLICACION.json) no acreditan métricas aún. El MP4 se entregó en privado. Sus recursos se preservan para el lote (2/5 aprobados); no se envió un ZIP de lote ni se subieron medios a Git.
