#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
LEAN="${LEAN:-lean}"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"$LEAN" --version
"$LEAN" Ejemplos.lean | tee "$tmp/ok"
grep -F 'cuadrado (n : Nat) : Nat' "$tmp/ok"
grep -x '25' "$tmp/ok"
grep -x '144' "$tmp/ok"
for theorem in dos_mas_tres suma_cero cero_suma reescritura conjuncion; do
  grep -Fx "'$theorem' does not depend on any axioms" "$tmp/ok"
done
grep -Fx "'simplificar' depends on axioms: [propext]" "$tmp/ok"
if "$LEAN" Error.lean >"$tmp/error" 2>&1; then
  echo 'FAIL: rfl aceptó igualdad falsa'; exit 1
fi
cat "$tmp/error"
grep -F 'error:' "$tmp/error"
"$LEAN" Incompleta.lean | tee "$tmp/sorry"
grep -F 'sorryAx' "$tmp/sorry"
grep -F 'warning:' "$tmp/sorry"
printf 'PASS: controles positivos y negativos\n'
