#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
LEAN_BIN="${LEAN_BIN:-lean}"
"$LEAN_BIN" --version
"$LEAN_BIN" Ejemplo.lean
echo 'PASS: Ejemplo.lean'
negative=$(mktemp)
incomplete=$(mktemp)
trap 'rm -f "$negative" "$incomplete"' EXIT
if "$LEAN_BIN" Error.lean >"$negative" 2>&1; then
  echo 'FAIL: la proposición falsa fue aceptada'; exit 1
fi
cat "$negative"
grep -q 'error:' "$negative"
echo 'PASS: Error.lean rechazado'
"$LEAN_BIN" Incompleta.lean >"$incomplete" 2>&1
cat "$incomplete"
grep -q 'sorryAx' "$incomplete"
echo 'PASS: dependencia de sorryAx detectada'
