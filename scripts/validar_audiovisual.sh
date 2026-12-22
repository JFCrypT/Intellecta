#!/usr/bin/env bash
# Prueba de integración audiovisual, no es un servicio de publicación.
set -euo pipefail
cd "$(dirname "$0")/.."
MODELOS="${1:-build/voz/modelos}"
DESTINO="${2:-build/validacion-audiovisual}"
TEMA="${3:-pendulo_invertido}"
case "$TEMA" in pendulo_invertido|rc_carga|pendulo_pid|circuitos_rc_rl_rlc|transformada_laplace) ;; *) echo "Caso no implementado" >&2; exit 2;; esac
if [ -e "$DESTINO" ]; then
    echo "El destino de evidencia ya existe; usar una ruta nueva." >&2
    exit 1
fi
mkdir -p "$DESTINO"
export INTELLECTA_HILOS="${INTELLECTA_HILOS:-2}"
export OMP_NUM_THREADS="$INTELLECTA_HILOS"
export OPENBLAS_NUM_THREADS="$INTELLECTA_HILOS"
INICIO=$(date +%s)
if [ "$TEMA" = pendulo_invertido ]; then
    bash scripts/producir_ep001.sh "$MODELOS" "$DESTINO" 2>&1 | tee "$DESTINO/produccion.txt"
    python -m src.produccion.validar --raiz "$DESTINO" --informe "$DESTINO/validacion.json" 2>&1 | tee "$DESTINO/qa.txt"
else
    # El pipeline requiere un directorio de salida nuevo, para no sobrescribir pruebas.
    rmdir "$DESTINO"
    LOG=$(mktemp)
    set +e
    python -m src.produccion.pipeline --tema "$TEMA" --modelos "$MODELOS" --salida "$DESTINO" 2>&1 | tee "$LOG"
    ESTADO=${PIPESTATUS[0]}
    set -e
    mkdir -p "$DESTINO"
    mv "$LOG" "$DESTINO/produccion.txt"
    if [ -f "$DESTINO/validacion.json" ]; then cp "$DESTINO/validacion.json" "$DESTINO/qa.txt"; fi
    if [ "$ESTADO" -ne 0 ]; then exit "$ESTADO"; fi
fi
python -m pip freeze > "$DESTINO/dependencias.txt"
printf 'tiempo_total_s=%s\n' "$(( $(date +%s) - INICIO ))" > "$DESTINO/tiempo.txt"
