import unittest
from src.produccion.temas import laplace_divulgacion as laplace
from src.produccion.pipeline import tema_validado
from src.produccion.validar import leer_srt

class RevisionV010(unittest.TestCase):
    def test_guion(self):
        tema=tema_validado('transformada_laplace')
        self.assertEqual(len(laplace.CUES),8)
        self.assertEqual(len(tema.semillas.split(',')),8)
        self.assertEqual([x[2] for x in laplace.CUES],[x[2] for x in leer_srt(laplace.GUION)])
        self.assertEqual(laplace.DURATION,48)
    def test_ecuaciones(self):
        self.assertTrue(all(len(f)<=2 for f in laplace.FORMULAS))
        self.assertIn(r'\int_0^\infty',laplace.FORMULAS[1][0])
        for i in range(8):
            self.assertEqual(laplace.frame(i*6+4).size,(1080,1920))
