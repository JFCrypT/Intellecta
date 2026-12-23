"""Regresión de integridad de candidatos y recuperación del lote."""
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from PIL import Image
from pypdf import PdfReader

from preparar_revision import preparar
from validar_reserva import sha256, validar_reserva


class ReservaTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "reserva"
        self.root.mkdir()
        self.indice = []
        for i, count in enumerate((10, 7, 4, 4, 5, 3, 3, 3, 6, 2, 4, 4, 4, 4, 10, 10), 1):
            cs = f"CS{i:03}"
            folder = self.root / cs
            folder.mkdir()
            (folder / "QA.md").write_text("QA de fixture", encoding="utf-8")
            fotos = []
            # Contenido sintético deliberadamente uniforme para pruebas rápidas.
            for n in range(1, count + 1):
                p = folder / f"{cs}_{n:02}.png"
                Image.new("RGB", (1080, 1350), (i, n, 100)).save(p)
                fotos.append({"nombre": p.name, "bytes": p.stat().st_size, "sha256": sha256(p)})
            item = {"id": cs, "version": "v2.0" if i == 1 else "v1.0", "archivos": fotos}
            self.indice.append(item)
            self.escribir_manifiesto(item)
        self.escribir_indice()

    def escribir_manifiesto(self, item):
        (self.root / item["id"] / "MANIFEST_REVISION.json").write_text(
            json.dumps({**item, "estado": "pendiente"}), encoding="utf-8")

    def escribir_indice(self):
        (self.root / "INDICE_REVISION.json").write_text(json.dumps(self.indice), encoding="utf-8")

    def foto(self):
        return self.root / "CS001" / "CS001_01.png"

    def test_lote_16_83_sin_escritura_y_zip_exacto(self):
        no_incluir = self.root / "CS001" / "material_no_registrado.txt"
        no_incluir.write_text("no empaquetar")
        # Una vista de contacto histórica no es una lámina candidata.
        (self.root / "CS001" / "CS001_contacto.png").write_bytes(self.foto().read_bytes())
        before = {p: sha256(p) for p in self.root.rglob("*") if p.is_file()}
        piezas = validar_reserva(self.root)
        self.assertEqual((len(piezas), sum(len(p["archivos"]) for p in piezas)), (16, 83))
        self.assertEqual(piezas[0]["version"], "v2.0")
        salida = Path(self.tmp.name) / "salida"
        resultado = preparar(self.root, salida)
        self.assertEqual([p["paginas"] for p in resultado["pdfs"]], [39, 44])
        for pdf in resultado["pdfs"]:
            self.assertEqual(len(PdfReader(str(salida / pdf["archivo"])).pages), pdf["paginas"])
        with zipfile.ZipFile(salida / resultado["zip"]) as z:
            self.assertEqual(len([n for n in z.namelist() if n.endswith(".png")]), 83)
            self.assertNotIn("CS001/material_no_registrado.txt", z.namelist())
            self.assertNotIn("CS001/CS001_contacto.png", z.namelist())
            self.assertEqual(json.loads(z.read("INDICE_REVISION.json")), self.indice)
        self.assertEqual(before, {p: sha256(p) for p in self.root.rglob("*") if p.is_file()})
        with self.assertRaisesRegex(ValueError, "ya existe"):
            preparar(self.root, salida)

    def test_hash_incorrecto_rechazado(self):
        self.indice[0]["archivos"][0]["sha256"] = "0" * 64
        self.escribir_manifiesto(self.indice[0])
        self.escribir_indice()
        salida = Path(self.tmp.name) / "no_debe_existir"
        with self.assertRaisesRegex(ValueError, "SHA-256 distinto"):
            preparar(self.root, salida)
        self.assertFalse(salida.exists())

    def test_extra_no_registrado_rechazado(self):
        (self.root / "CS001/CS001_11.png").write_bytes(self.foto().read_bytes())
        with self.assertRaisesRegex(ValueError, "PNG faltantes o no registrados"):
            validar_reserva(self.root, ["CS001"])

    def test_version_incompatible_rechazada(self):
        item = {**self.indice[0], "version": "v1.0"}
        self.escribir_manifiesto(item)
        with self.assertRaisesRegex(ValueError, "no coincide con índice"):
            validar_reserva(self.root, ["CS001"])

    def test_ruta_no_valida_rechazada(self):
        self.indice[0]["archivos"][0]["nombre"] = "../fuera.png"
        self.escribir_indice()
        with self.assertRaisesRegex(ValueError, "nombres/orden inválidos"):
            validar_reserva(self.root)


if __name__ == "__main__":
    unittest.main()

