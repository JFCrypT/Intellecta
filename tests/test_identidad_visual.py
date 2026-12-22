import hashlib
from pathlib import Path
import unittest

from PIL import Image, ImageChops

from src.produccion.temas import marca_visual


RAIZ = Path(__file__).resolve().parents[1]
IDENTIDAD = RAIZ / "assets" / "identidad"


class IdentidadVisual(unittest.TestCase):
    def test_originales_integros(self):
        esperados = {
            "Intellecta_Imagen_Perfil.png": (
                (1254, 1254),
                "0de2930fa291df64b81b700b6eb2a2ee2be2fe855ac82f4b26dc3e71018e364b",
            ),
            "Intellecta_Publicacion_Inaugural.png": (
                (941, 1672),
                "ef976cddeb87c3626313d025afc54971a7705ba2da1ff2bb3bb6d6bc34877fbb",
            ),
        }
        for nombre, (size, sha256) in esperados.items():
            with self.subTest(nombre=nombre):
                archivo = IDENTIDAD / nombre
                self.assertEqual(hashlib.sha256(archivo.read_bytes()).hexdigest(), sha256)
                with Image.open(archivo) as original:
                    self.assertEqual(original.format, "PNG")
                    self.assertEqual(original.size, size)
                    original.verify()

    def test_marca_solo_en_su_area_del_frame(self):
        base = Image.new("RGB", (1080, 1920), "black")
        frame = base.copy()
        marca_visual.aplicar_marca(frame)
        x, y = marca_visual.ORIGEN
        lado = marca_visual.LADO
        self.assertEqual(ImageChops.difference(base, frame).getbbox(), (x, y, x+lado, y+lado))
        with Image.open(marca_visual.PERFIL) as original:
            esperado = original.convert("RGBA")
            esperado.thumbnail((lado, lado), Image.Resampling.LANCZOS)
            esperado = esperado.convert("RGB")
        resultado = frame.crop((x, y, x+lado, y+lado))
        self.assertIsNone(ImageChops.difference(resultado, esperado).getbbox())
