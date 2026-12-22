"""Monta la revisión RC/RL/RLC de EP002 con una pista externa documentada."""
import argparse
from functools import partial
from hashlib import file_digest
import json
from math import isfinite
from pathlib import Path
import re
from types import SimpleNamespace

from src.produccion.temas import rlc
from src.produccion.validar import verificar_paquete
from src.voz.montaje import ejecutar


def validar_pista(ruta, sha256_esperado, credito, inicio_s):
    if not re.fullmatch(r"[0-9a-fA-F]{64}", sha256_esperado):
        raise ValueError("Se requiere un SHA-256 de 64 caracteres hexadecimales.")
    credito = credito.strip()
    if not credito or not credito.isprintable() or len(credito) > 96:
        raise ValueError("El crédito debe tener entre 1 y 96 caracteres imprimibles en una línea.")
    if not isfinite(inicio_s) or inicio_s < 0:
        raise ValueError("El inicio de la música debe ser finito y no negativo.")
    with ruta.open("rb") as archivo:
        sha256 = file_digest(archivo, "sha256").hexdigest()
    if sha256 != sha256_esperado.lower():
        raise ValueError("El archivo musical no coincide con su SHA-256 documentado.")
    return {"sha256": sha256, "credito": credito, "inicio_s": inicio_s}


def render_con_credito(credito):
    return SimpleNamespace(W=rlc.W, H=rlc.H, CUES=rlc.CUES, MINIMO_ESCENA=rlc.MINIMO_ESCENA,
                           frame=partial(rlc.frame, credito_musica=credito))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raiz", type=Path, required=True)
    p.add_argument("--musica", type=Path, required=True, help="pista local con derechos documentados")
    p.add_argument("--sha256-musica", required=True)
    p.add_argument("--credito-musica", required=True, help="título, autor y licencia")
    p.add_argument("--inicio-musica", type=float, default=0.0)
    args = p.parse_args(argv)
    salida = args.raiz / "montaje"
    if salida.exists():
        p.error("El montaje ya existe; usá un directorio nuevo.")
    try:
        pista = validar_pista(args.musica, args.sha256_musica, args.credito_musica, args.inicio_musica)
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    nombre = "Intellecta_EP002_RC_RL_RLC_revision.mp4"
    ejecutar(args.raiz / "seleccion", salida, render_con_credito(pista["credito"]), nombre,
             pista_musical=args.musica, inicio_musica_s=pista["inicio_s"])
    informe = verificar_paquete(args.raiz, rlc.GUION, nombre, tipo="revision_ep002_rc_rl_rlc",
                                duracion_limites=(77, 120))
    informe["pista_musical"] = pista
    (args.raiz / "validacion.json").write_text(json.dumps(informe, ensure_ascii=False, indent=2) + "\n",
                                              encoding="utf-8")
    print(json.dumps(informe, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
