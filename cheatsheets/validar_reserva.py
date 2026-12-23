"""Valida candidatas existentes sin modificar manifiestos ni imágenes."""
import argparse
import hashlib
import json
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
ID = re.compile(r"CS[0-9]{3}")
VERSION = re.compile(r"v[0-9]+\.[0-9]+(?:\.[0-9]+)?")
HASH = re.compile(r"[0-9a-f]{64}")


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def archivo(path):
    exigir(path.is_file() and not path.is_symlink(), f"Archivo inválido: {path}")
    return path


def leer_json(path):
    return json.loads(archivo(path).read_text(encoding="utf-8"))


def leer_indice(root=ROOT):
    root = Path(root)
    indice = leer_json(root / "INDICE_REVISION.json")
    exigir(isinstance(indice, list) and bool(indice), "Índice vacío o inválido")
    ids = []
    for item in indice:
        exigir(isinstance(item, dict), "Entrada inválida en el índice")
        cs, version, fotos = (item.get(k) for k in ("id", "version", "archivos"))
        exigir(isinstance(cs, str) and ID.fullmatch(cs), f"ID inválido: {cs!r}")
        exigir(isinstance(version, str) and VERSION.fullmatch(version),
               f"Versión inválida: {cs} {version!r}")
        exigir(isinstance(fotos, list) and 1 <= len(fotos) <= 10,
               f"{cs}: se requieren 1–10 láminas")
        for n, foto in enumerate(fotos, 1):
            exigir(isinstance(foto, dict), f"{cs}: entrada de imagen inválida")
            exigir(foto.get("nombre") == f"{cs}_{n:02}.png",
                   f"{cs}: nombres/orden inválidos")
            digest = foto.get("sha256")
            exigir(isinstance(digest, str) and HASH.fullmatch(digest),
                   f"{cs}: SHA-256 inválido")
            tam = foto.get("bytes")
            exigir(type(tam) is int and 0 < tam < 8 * 1024 * 1024,
                   f"{cs}: tamaño inválido")
        exigir(cs not in ids, f"ID duplicado: {cs}")
        ids.append(cs)
    exigir(ids == sorted(ids), "El índice no respeta el orden de ID")
    return indice


def validar_reserva(root=ROOT, ids=None):
    root = Path(root)
    indice = leer_indice(root)
    conocidos = {p["id"] for p in indice}
    if ids is not None:
        exigir(len(ids) == len(set(ids)) and set(ids) <= conocidos,
               "ID duplicado o desconocido")
    seleccion = [p for p in indice if ids is None or p["id"] in ids]
    for item in seleccion:
        cs = item["id"]
        carpeta = root / cs
        exigir(carpeta.is_dir() and not carpeta.is_symlink(), f"Carpeta inválida: {cs}")
        manifest = leer_json(carpeta / "MANIFEST_REVISION.json")
        exigir(isinstance(manifest, dict) and all(
            manifest.get(k) == item[k] for k in ("id", "version", "archivos")),
            f"{cs}: manifiesto de pieza no coincide con índice")
        archivo(carpeta / "QA.md")
        nombres = {foto["nombre"] for foto in item["archivos"]}
        encontrados = {p.name for p in carpeta.iterdir()
                       if p.suffix.lower() == ".png" and p.name != f"{cs}_contacto.png"}
        exigir(encontrados == nombres, f"{cs}: PNG faltantes o no registrados: "
               f"{sorted(encontrados ^ nombres)}")
        for foto in item["archivos"]:
            path = archivo(carpeta / foto["nombre"])
            exigir(path.stat().st_size == foto["bytes"], f"Tamaño distinto: {path}")
            exigir(sha256(path) == foto["sha256"], f"SHA-256 distinto: {path}")
            with Image.open(path) as im:
                exigir(im.format == "PNG" and im.size == (1080, 1350) and im.mode == "RGB",
                       f"Formato inválido: {path}")
                im.verify()
            with Image.open(path) as im:
                im.load()
    return seleccion


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("ids", nargs="*", help="IDs a verificar; por defecto, todos")
    args = parser.parse_args()
    try:
        piezas = validar_reserva(args.root, args.ids or None)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Validación fallida: {exc}\n")
    print(json.dumps({"piezas": len(piezas), "laminas": sum(len(p["archivos"]) for p in piezas),
                      "revisiones": [{"id": p["id"], "version": p["version"]} for p in piezas]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
