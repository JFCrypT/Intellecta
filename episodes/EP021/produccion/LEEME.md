# EP021 · PLC: qué es y cómo se programa

Simulación de un banco didáctico de llenado de agua; no hay equipo físico, compilación ni certificación. El orden Leer → Ejecutar → Actualizar es un modelo convencional simplificado; no incluye comunicaciones, interrupciones, E/S inmediatas, filtrado ni peculiaridades de tareas o buses. El dibujo solo representa el flujo de señales, no un plano de conexiones para instalación real.

- DI0: `Solicitud`, pulsador de llenado.
- DI1: `NivelOK`, permiso lógico del sensor; verdadero por debajo del límite.
- DO0: `Valvula`, orden de abrir la electroválvula normalmente cerrada, simulada.

El ejemplo no enclava: `Valvula := Solicitud AND NivelOK;`, con tres variables BOOL. Los dos contactos Ladder son instrucciones de evaluación de bits, no contactos que se estén cableando; la bobina ordinaria escribe el resultado verdadero o falso. Al alcanzar el límite cae DI1 antes de que cambie la copia de entradas. La orden de cierre se calcula con esa copia y DO0 se actualiza al escribir las salidas; el nivel mostrado es ilustrativo, no un cálculo de caudal. No se presenta como un control de seguridad, protección de sobrellenado ni instalación industrial real.

[IEC 61131-3:2025 (LD y ST)](https://webstore.iec.ch/en/publication/68533) · [AutomationDirect, PLC Scan Fundamentals](https://www.automationdirect.com/library/article/plc-scan-fundamentals?category=programmable-control) · [Ejemplo de programación Ladder del fabricante](https://www.automationdirect.com/clickplcs/clickplus/getting-started/programming) (referencia de lenguaje, no fuente del caso ni hardware de la animación).

## Plan visual

1. Flujo de señal: entradas, PLC, válvula y tanque.
2. PLC genérico en riel DIN: CPU, bornes DI/DO, LEDs PWR, RUN y ERR.
3. Solicitud de llenado y permiso de nivel como señales distintas.
4. Lectura y copia de entradas.
5. Resaltado sucesivo de lectura, programa y salida.
6. Dos contactos Ladder en serie.
7. Bobina lógica, apertura de válvula y entrada de agua.
8. El nivel llega al límite: DI1 cae antes que la copia y que DO0.
9. La asignación booleana en ST.
10. Equivalencia Ladder/ST.
11. Límites del modelo cíclico, no es una función de seguridad.
12. Tabla de verdad y crédito musical.

Guion canónico: `guion.srt`, 12 escenas × 6 s (72 s nominales). La sincronización montada depende de la voz. Las tomas seleccionadas van en `$SALIDA/seleccion`.

```bash
python -m scripts.montar_ep021 --raiz "$SALIDA" --musica "$PISTA" --sha256-musica "$SHA_PISTA" --credito-musica "$CREDITO" --fuente-musica "$FUENTE" --licencia-musica "$LICENCIA" --inicio-musica "$OFFSET"
python -m scripts.verificar_asr_video --video "$SALIDA/montaje/Intellecta_EP021_PLC_revision.mp4" --plan "$SALIDA/montaje/sincronizacion.json" --modelo "$MODELO_WHISPER" --salida "$SALIDA/asr_aac_final.json"
```

Usar Orpheus Rioplatense 1795 y pista distinta a EP001 con licencia y crédito verificados. Validar legibilidad, sincronización, QA perceptiva sobre el audio real, ASR, decodificación, fuentes y derechos. Las vistas previas corresponden al renderer, no a un corte final aprobado. No subir medios a GitHub.
