import unittest
import numpy as np
from scipy.integrate import quad
from src.audio.musica import BPM,cortina,mezclar
from src.produccion.temas import pid,laplace

class RevisionV08(unittest.TestCase):
    def test_ganancias(self):
        self.assertEqual(pid.GANANCIAS,('Kp = 40 N/rad','Ki = 8 N/(rad·s)','Kd = 10 N·s/rad'))
        self.assertTrue(all(pid.fuente(26).getlength(x)<275 for x in pid.GANANCIAS))
    def test_laplace_integral(self):
        for s in (0.,1.,.5+2j):
            z=quad(lambda t:np.real(np.exp(-(1+s)*t)),0,np.inf)[0]+1j*quad(lambda t:np.imag(np.exp(-(1+s)*t)),0,np.inf)[0]
            self.assertAlmostEqual(z,laplace.transferencia(s))
    def test_laplace_rc(self):
        self.assertAlmostEqual(laplace.escalon(1),1-np.exp(-1))
        self.assertAlmostEqual(abs(laplace.transferencia(1j)),1/np.sqrt(2))
        self.assertEqual(laplace.DURATION,84)
    def test_cortina_reproducible(self):
        self.assertEqual(BPM,128)
        with self.assertRaises(RuntimeError): cortina(48000)
        with self.assertRaises(ValueError): mezclar(np.ones(48000)*.1)
    def test_fotogramas(self):
        for t in (0,15,21,45,57,71.9):
            self.assertEqual(laplace.frame(t).size,(1080,1920))
        self.assertEqual(pid.frame(29).size,(1080,1920))
