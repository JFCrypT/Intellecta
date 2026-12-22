"""Monta EP001 con tomas ya sintetizadas y música con atribución registrada."""
import argparse
from functools import partial
from hashlib import file_digest
import json
from math import isfinite
from pathlib import Path
from types import SimpleNamespace

from src.produccion.temas import pid
from src.produccion.validar import verificar_paquete
from src.voz.montaje import ejecutar


NUEVA_PISTA_SHA256 = "ba5ae64c93e83b66c978db7f97952e996603175832c242d51ba8f5953e761e77"
HISTORICA_SHA256 = "7c570cd7f2d0611fca3d6e411490bc22e1c95473a93583e93888cbb0472ddcb4"
PISTAS = {
    NUEVA_PISTA_SHA256: ("Newer Wave · Kevin MacLeod · CC BY 4.0", 0.0),
    HISTORICA_SHA256: ("Electric Dreams · Scott Buckley · CC BY 4.0", 28.0),
}


def resolver_musica(ruta, credito=None, inicio_s=None, *, pista_predeterminada=False):
    """Asocia cada pista conocida al crédito correcto por su contenido, no su nombre."""
    with ruta.open("rb") as audio:
        sha256 = file_digest(audio, "sha256").hexdigest()
    conocida = PISTAS.get(sha256)
    if pista_predeterminada and sha256 != NUEVA_PISTA_SHA256:
        raise ValueError("El MP3 predeterminado no coincide con el SHA-256 de Newer Wave.")
    if credito is not None:
        credito = credito.strip()
        if not credito or not credito.isprintable() or len(credito) > 96:
            raise ValueError("El crédito debe tener entre 1 y 96 caracteres imprimibles en una línea.")
    if conocida:
        if credito is not None and credito != conocida[0]:
            raise ValueError("El crédito no coincide con la pista documentada.")
        credito = conocida[0]
    elif credito is None:
        raise ValueError("Pista no identificada: indicá --credito-musica y documentá sus derechos.")
    if inicio_s is None:
        inicio_s = conocida[1] if conocida else 0.0
    if not isfinite(inicio_s) or inicio_s < 0:
        raise ValueError("El inicio de la música debe ser un número finito no negativo.")
    return {"sha256": sha256, "credito": credito, "inicio_s": inicio_s}


def render_con_credito(credito):
    return SimpleNamespace(W=pid.W, H=pid.H, CUES=pid.CUES, MINIMO_ESCENA=pid.MINIMO_ESCENA,
                           frame=partial(pid.frame, credito_musica=credito))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raiz", type=Path, required=True)
    p.add_argument("--musica", type=Path, help="MP3 local; por defecto, newer-wave.mp3 dentro de --raiz")
    p.add_argument("--inicio-musica", type=float, help="Inicio en segundos; por defecto 0 para Newer Wave")
    p.add_argument("--credito-musica", help="Crédito explícito para una pista no identificada")
    args = p.parse_args()
    ruta = args.musica if args.musica is not None else args.raiz / "newer-wave.mp3"
    try:
        musica = resolver_musica(ruta, args.credito_musica, args.inicio_musica,
                                  pista_predeterminada=args.musica is None)
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    nombre = "Intellecta_EP001_PID_revision.mp4"
    if (args.raiz / "montaje").exists():
        p.error("El montaje ya existe; usá un directorio nuevo.")
    ejecutar(args.raiz / "seleccion", args.raiz / "montaje", render_con_credito(musica["credito"]),
             nombre, pista_musical=ruta, inicio_musica_s=musica["inicio_s"])
    informe = verificar_paquete(args.raiz, pid.GUION, nombre,
        tipo="revision_ep001_pid", duracion_limites=(65, 100))
    informe["pista_musical"] = musica
    (args.raiz / "validacion.json").write_text(json.dumps(informe, ensure_ascii=False, indent=2) + "\n",
                                              encoding="utf-8")
    print(json.dumps(informe, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
