import unittest
import numpy as np
from src.produccion.pipeline import CATALOGO, RAIZ, tema_validado
from src.produccion.temas import rc
from src.produccion.validar import leer_srt
from src.voz.qa_transcripcion import normalizar, distancia


class CatalogoTests(unittest.TestCase):
    def test_catalogo(self):
        self.assertEqual(set(CATALOGO), {"pendulo_invertido", "rc_carga", "pendulo_pid", "circuitos_rc_rl_rlc", "transformada_laplace"})
        for clave, tema in CATALOGO.items():
            self.assertEqual(len(leer_srt(RAIZ / tema.guion)), len(tema.semillas.split(",")))
            self.assertEqual(tema_validado(clave), tema)
            self.assertTrue(tema.video.endswith(".mp4"))

    def test_tema_no_implementado(self):
        for clave in ("kalman", "../rc", "Explicá la física cuántica"):
            with self.assertRaises(ValueError):
                tema_validado(clave)

    def test_rc(self):
        self.assertEqual(rc.TAU, 1)
        self.assertAlmostEqual(float(rc.tension(0)), 0)
        self.assertAlmostEqual(float(rc.corriente(0)), 0.005)
        self.assertAlmostEqual(float(rc.tension(rc.TAU)/rc.V), 1-np.exp(-1))
        self.assertAlmostEqual(float(rc.tension(5*rc.TAU)/rc.V), 1-np.exp(-5))
        t = np.linspace(0,5,100)
        self.assertTrue(np.all(np.diff(rc.tension(t))>0))
        self.assertTrue(np.all(np.diff(rc.corriente(t))<0))
        self.assertTrue(np.all(rc.tension(t[1:],r=2*rc.R)<rc.tension(t[1:])))

    def test_cues(self):
        self.assertEqual(len(rc.CUES), 8)
        self.assertEqual([c[2] for c in rc.CUES], [x[2] for x in leer_srt(rc.GUION)])
        self.assertEqual(rc.CUES[-1][1], rc.DURATION)

    def test_porcentaje_escrito(self):
        self.assertEqual(normalizar("63%"), normalizar("sesenta y tres por ciento"))
        self.assertEqual(normalizar("99 %"), normalizar("noventa y nueve por ciento"))
        self.assertGreater(distancia(normalizar("63%"),normalizar("64%")),0)
        self.assertNotEqual(normalizar("63,2%"), normalizar("63%"))
        self.assertNotEqual(normalizar("63"), normalizar("63%"))


if __name__ == "__main__":
    unittest.main()
