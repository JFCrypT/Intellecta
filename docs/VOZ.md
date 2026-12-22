# Motor de voz — evaluación inicial
> Registro histórico del adaptador SURUS. No es un proveedor activo. La [decisión vigente](VOZ_MASCULINA.md) mantiene Orpheus Rioplatense 1795 (`male`) en síntesis remota directa, no esta API ni otras voces.
Fecha: 21/12/2026

## Decisión provisional
Evaluar primero SURUS Orpheus Rioplatense 1795 mediante su API documentada.
Se selecciona la voz femenina de catálogo porque el ejemplo oficial identifica `female`; no se usa clonación ni audio de referencia. No es una selección definitiva de narrador.

- Modelo: surus-lat/Llama-3.2-3B-Orpheus-Rioplatense-1795
- API: https://api.surus.dev/functions/v1/audio/speech
- Catálogo: https://api.surus.dev/functions/v1/models
- Tarifa publicada: 0,000225 por segundo de salida, unidad monetaria por confirmar en el panel. Para 34 segundos: 0,00765 unidades monetarias.
- La ficha del modelo anuncia créditos de prueba, pero su disponibilidad actual, los términos de uso comercial y la existencia de un bloqueo efectivo de cargos no se confirmaron.
- SpeechGen: descartado para el piloto autónomo sin gasto adicional porque su documentación requiere una cuenta paga para la API.
- Piper Daniela: excluido de la lista de voces para uso comercial por el linaje Lessac, según el mantenedor. No aprobado.

## Prueba y seguridad
Comprobar cuenta y créditos gratuitos en el proveedor, sin habilitar facturación ni recargas automáticas. Si no es posible asegurar coste adicional cero, no realizar la síntesis. No incluir claves en Git, enlaces ni mensajes.

Desde la raíz del repositorio:
```bash
read -rsp "Clave API de SURUS: " SURUS_API_KEY
echo
export SURUS_API_KEY
python3 -m src.voz.surus catalogo
# Solo si los créditos gratuitos y el bloqueo de cargos se verificaron:
python3 -m src.voz.surus muestra --credito-gratuito-verificado
unset SURUS_API_KEY
```
La segunda operación descarga una muestra de voz generada por el proveedor remoto. El cliente local solamente administra la prueba; no contiene modelos ni realiza inferencia. La muestra se guarda en build/voz/muestra_surus.wav, excluido de Git. El cliente no reintenta automáticamente y reutiliza una muestra válida ya existente. El parámetro de confirmación no limita cargos en el proveedor.

## Pruebas
Seis pruebas unitarias con respuestas simuladas: WAV directo, JSON/base64, error, bloqueo de presupuesto, catálogo/caché y modelo ausente. No acreditan el servicio real, la licencia ni el acento.

Pendiente: autenticación, catálogo y llamada real, escucha de pronunciación y acento, consistencia, términos comerciales, coste y límite efectivo. EP001 sigue en cuarentena. No se habilitó publicación.

## Fuentes
- https://surus.readthedocs.io/es/latest/apis/audio-speech/
- https://surus.readthedocs.io/es/latest/apis/models-endpoint/
- https://surus.readthedocs.io/es/latest/pricings/
- https://surus.readthedocs.io/es/latest/comenzando/autenticacion/
- https://huggingface.co/surus-ai/Llama-3.2-3B-Orpheus-Rioplatense-1795
- https://mail.speechgen.io/en/node/api/
- https://github.com/OHF-Voice/piper1-gpl/issues/333
