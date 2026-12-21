#!/usr/bin/env bash
# Prueba del pipeline EP001, no es un servicio de publicación.
set -euo pipefail
cd "$(dirname "$0")/.."
MODELOS="${1:-build/voz/modelos}"
DESTINO="${2:-build/validacion-audiovisual}"
if [ -e "$DESTINO" ]; then
    echo "El destino de evidencia ya existe; usar una ruta nueva." >&2
    exit 1
fi
mkdir -p "$DESTINO"
export INTELLECTA_HILOS="${INTELLECTA_HILOS:-2}"
export OMP_NUM_THREADS="$INTELLECTA_HILOS"
export OPENBLAS_NUM_THREADS="$INTELLECTA_HILOS"
INICIO=$(date +%s)
bash scripts/producir_ep001.sh "$MODELOS" "$DESTINO" 2>&1 | tee "$DESTINO/produccion.txt"
python -m src.produccion.validar --raiz "$DESTINO" --informe "$DESTINO/validacion.json" 2>&1 | tee "$DESTINO/qa.txt"
python -m pip freeze > "$DESTINO/dependencias.txt"
printf 'tiempo_total_s=%s\n' "$(( $(date +%s) - INICIO ))" > "$DESTINO/tiempo.txt"
