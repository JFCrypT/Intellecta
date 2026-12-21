#!/usr/bin/env bash
# Localiza tipografías Inter instaladas en la máquina remota.
set -euo pipefail
cd "$(dirname "$0")/.."
DESTINO="${1:-build/fuentes}"
mkdir -p "$DESTINO"
regular=$(find /usr/share/fonts -type f \( -iname 'Inter-Regular.otf' -o -iname 'Inter-Regular.ttf' -o -iname 'Inter_400Regular.ttf' \) -print -quit)
bold=$(find /usr/share/fonts -type f \( -iname 'Inter-Bold.otf' -o -iname 'Inter-Bold.ttf' -o -iname 'Inter_700Bold.ttf' \) -print -quit)
test -n "$regular" && test -n "$bold" || { echo "Inter Regular/Bold no disponibles" >&2; exit 1; }
ln -sf "$regular" "$DESTINO/Inter-Regular.otf"
ln -sf "$bold" "$DESTINO/Inter-Bold.otf"
printf '%s\n' "$(realpath "$DESTINO")"
