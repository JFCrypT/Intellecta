"""Marca vigente para los renderers actuales, sin alterar los PNG originales."""
from functools import lru_cache
from pathlib import Path

from PIL import Image


PERFIL = Path(__file__).resolve().parents[3] / "assets/identidad/Intellecta_Imagen_Perfil.png"
ORIGEN = (52, 80)
LADO = 88


@lru_cache(maxsize=1)
def _perfil_para_frame():
    with Image.open(PERFIL) as original:
        marca = original.convert("RGBA")
    marca.thumbnail((LADO, LADO), Image.Resampling.LANCZOS)
    return marca


def aplicar_marca(imagen):
    """Superpone una copia a escala, sin recorte y sin escribir el recurso."""
    marca = _perfil_para_frame()
    x, y = ORIGEN
    destino = (x + (LADO - marca.width) // 2, y + (LADO - marca.height) // 2)
    imagen.paste(marca, destino, marca)
