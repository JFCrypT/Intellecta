"""Monta EP001 con tomas ya sintetizadas y música con atribución registrada."""
import argparse
import json
from pathlib import Path

from src.produccion.temas import pid
from src.produccion.validar import verificar_paquete
from src.voz.montaje import ejecutar


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raiz", type=Path, required=True)
    p.add_argument("--musica", type=Path, required=True)
    p.add_argument("--inicio-musica", type=float, default=28)
    args = p.parse_args()
    if args.inicio_musica < 0:
        p.error("El inicio de la música no puede ser negativo.")
    nombre = "Intellecta_EP001_PID_revision.mp4"
    if (args.raiz / "montaje").exists():
        p.error("El montaje ya existe; usá un directorio nuevo.")
    ejecutar(args.raiz / "seleccion", args.raiz / "montaje", pid, nombre,
             pista_musical=args.musica, inicio_musica_s=args.inicio_musica)
    informe = verificar_paquete(args.raiz, pid.GUION, nombre,
        tipo="revision_ep001_pid", duracion_limites=(65, 100))
    (args.raiz / "validacion.json").write_text(json.dumps(informe, indent=2) + "\n")
    print(json.dumps(informe, indent=2))


if __name__ == "__main__":
    main()
