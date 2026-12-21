import json
from pathlib import Path
import shutil
import tempfile
import unittest

from src.produccion.validar import leer_srt, verificar_paquete

RAIZ = Path(__file__).resolve().parents[1]
EP = RAIZ / "episodes/EP001/versiones/v0.3"
GUION = RAIZ / "episodes/EP001/subtitles/subtitulos.srt"


class PruebasValidacionAudiovisual(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name)

    def test_srt_orden_correcto(self):
        self.assertEqual(len(leer_srt(GUION)), 8)

    def test_srt_orden_invalido(self):
        p = self.raiz / "invalid.srt"
        p.write_text("2\n00:00:00,000 --> 00:00:02,000\nPrueba\n")
        with self.assertRaises(ValueError):
            leer_srt(p)

    def test_paquete_incompleto_rechazado(self):
        with self.assertRaises(FileNotFoundError):
            verificar_paquete(self.raiz,GUION)

    def preparar(self, medios=True):
        (self.raiz/"montaje").mkdir()
        (self.raiz/"seleccion").mkdir()
        for src,dst in [
            (EP/"subtitles/subtitulos.srt", "montaje/subtitulos.srt"),
            (EP/"qa/sincronizacion.json", "montaje/sincronizacion.json"),
            (EP/"qa/seleccion_tomas.json", "seleccion/seleccion.json"),
            (EP/"voz/narracion.json", "seleccion/narracion.json"),
        ]:
            shutil.copyfile(src,self.raiz/dst)
        if medios:
            p=EP/"media/Intellecta_EP001_narrador_masculino.mp4"
            if not p.exists() or not shutil.which("ffprobe") or not shutil.which("ffmpeg"):
                self.skipTest("Medios o FFmpeg no disponibles en clon Git")
            shutil.copyfile(p,self.raiz/"montaje/Intellecta_EP001_narrado.mp4")
            for wav in (EP/"voz").glob("voz_*.wav"):
                shutil.copyfile(wav,self.raiz/"seleccion"/wav.name)

    def test_prueba_integral_archivada(self):
        self.preparar()
        resultado=verificar_paquete(self.raiz,GUION)
        self.assertTrue(resultado["transcripcion_normalizada_pass"])
        self.assertFalse(resultado["publicacion_permitida"])
        self.assertEqual(resultado["estado"],"cuarentena")

    def test_rechaza_alteracion_de_guion(self):
        self.preparar(medios=False)
        p=self.raiz/"seleccion/narracion.json"
        d=json.loads(p.read_text());d["fragmentos"][0]["texto"]="Texto modificado"
        p.write_text(json.dumps(d))
        with self.assertRaisesRegex(ValueError,"Texto de la narración"):
            verificar_paquete(self.raiz,GUION)


if __name__=="__main__":
    unittest.main()
