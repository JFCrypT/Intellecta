"""Evidencia real de la variante masculina; no es una aprobación perceptiva."""
import hashlib
import json
from pathlib import Path
import unittest

EP = Path(__file__).resolve().parents[1]/"episodes/EP001/versiones/v0.3"


class TestEP001v03(unittest.TestCase):
    def test_estado_y_transcripcion(self):
        state=json.loads((EP/"estado.json").read_text())
        self.assertEqual(state["voz_solicitada"],"male")
        self.assertEqual(state["state"],"cuarentena")
        self.assertFalse(state["publish_allowed"])
        qa=json.loads((EP/"qa/seleccion_tomas.json").read_text())
        self.assertEqual(qa["palabras"],53)
        self.assertEqual(qa["ediciones"],0)
        self.assertEqual(len(qa["fragmentos"]),8)
        self.assertTrue(all(x["voz_solicitada"]=="male" for x in
                            json.loads((EP/"voz/narracion.json").read_text())["fragmentos"]))

    def test_sincronizacion(self):
        datos=json.loads((EP/"qa/sincronizacion.json").read_text())
        self.assertEqual(len(datos),8)
        self.assertEqual(datos[0]["inicio_cuadro"],0)
        for i,x in enumerate(datos):
            self.assertLessEqual(x["inicio_cuadro"]/30,x["voz_inicio_s"])
            self.assertLessEqual(x["voz_fin_s"],x["fin_cuadro"]/30)
            if i:
                self.assertEqual(datos[i-1]["fin_cuadro"],x["inicio_cuadro"])
        self.assertEqual(datos[-1]["fin_cuadro"],757)

    def test_hash_media(self):
        estado=json.loads((EP/"estado.json").read_text())
        p=EP/"media"/estado["archivo_video"]
        if not p.is_file():
            self.skipTest("MP4 no versionado en Git")
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),estado["sha256"])
        self.assertEqual(p.stat().st_size,estado["bytes"])
