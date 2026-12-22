"""Monta la revisión PLC de EP021 con una pista externa documentada."""
import argparse
from functools import partial
from hashlib import file_digest
import json
from math import isfinite
from pathlib import Path
import re
from types import SimpleNamespace

from src.produccion.temas import plc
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


def render_con_credito(credito, fuente, licencia):
    return SimpleNamespace(W=plc.W, H=plc.H, CUES=plc.CUES, MINIMO_ESCENA=plc.MINIMO_ESCENA,
                           frame=partial(plc.frame, credito_musica=credito, fuente_musica=fuente, licencia_musica=licencia))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raiz", type=Path, required=True)
    p.add_argument("--musica", type=Path, required=True, help="pista local con derechos documentados")
    p.add_argument("--sha256-musica", required=True)
    p.add_argument("--credito-musica", required=True, help="título, autor y licencia")
    p.add_argument("--fuente-musica", required=True, help="URL de la fuente")
    p.add_argument("--licencia-musica", required=True, help="URL de la licencia")
    p.add_argument("--inicio-musica", type=float, default=0.0)
    args = p.parse_args(argv)
    salida = args.raiz / "montaje"
    if salida.exists():
        p.error("El montaje ya existe; usá un directorio nuevo.")
    try:
        pista = validar_pista(args.musica, args.sha256_musica, args.credito_musica, args.inicio_musica)
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    for url in (args.fuente_musica, args.licencia_musica):
        if not re.fullmatch(r"https://[!-~]{1,80}", url):
            p.error("Fuentes y licencias: URL https de hasta 88 caracteres sin espacios.")
    if sum(len(plc.wrap(s, 800, 24)) for s in (f"Música: {pista['credito']}",
           "Fragmento adaptado a la mezcla", args.fuente_musica, args.licencia_musica)) > 5:
        p.error("El crédito y sus enlaces desbordan la zona visual.")
    pista.update(fuente=args.fuente_musica, licencia=args.licencia_musica)
    nombre = "Intellecta_EP021_PLC_revision.mp4"
    ejecutar(args.raiz / "seleccion", salida, render_con_credito(pista["credito"], pista["fuente"], pista["licencia"]), nombre,
             pista_musical=args.musica, inicio_musica_s=pista["inicio_s"])
    informe = verificar_paquete(args.raiz, plc.GUION, nombre, tipo="revision_ep021_plc",
                                duracion_limites=(60, 95))
    informe["pista_musical"] = pista
    (args.raiz / "validacion.json").write_text(json.dumps(informe, ensure_ascii=False, indent=2) + "\n",
                                              encoding="utf-8")
    print(json.dumps(informe, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
