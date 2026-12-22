import unittest
import numpy as np
from src.produccion.temas import laplace,plc_pid
from src.audio.musica import cortina,mezclar
from src.voz.montaje import SR

class RevisionV09(unittest.TestCase):
    def test_formulas_visibles(self):
        self.assertIn(r'\int_0^\infty',laplace.FORMULAS[1][1])
        self.assertIn('LCs^2+RCs+1',laplace.FORMULAS[12][0])
        self.assertEqual(len(laplace.FORMULAS),len(laplace.CUES))
        for i in range(len(laplace.CUES)):
            self.assertEqual(laplace.frame(i*6+5.5).size,(1080,1920))
            for f in laplace.FORMULAS[i]:
                eq=laplace.ecuacion(f); self.assertGreater(eq.width,20);self.assertGreater(eq.height,15)
    def test_fracciones_parciales(self):
        for s in (1.,2.,1+2j):self.assertAlmostEqual(1/(s*(s+1)),1/s-1/(s+1))
    def test_plc(self):
        t,pv,u=plc_pid.simular();self.assertTrue(np.all((u>=0)&(u<=100)))
        self.assertLess(abs(pv[-1]-80),.1);self.assertEqual(pv[0],20.)
    def test_cortina(self):
        x=cortina(4*SR);self.assertTrue(np.isfinite(x).all());self.assertAlmostEqual(float(np.sqrt(np.mean(x*x))),1,places=5)
        voz=np.zeros(4*SR,dtype=np.float32);voz[SR:3*SR]=.16*np.sin(2*np.pi*200*np.arange(2*SR)/SR)
        m,b=mezclar(voz);self.assertLess(np.max(abs(m)),.89)
        self.assertLess(np.sqrt(np.mean(b[SR:3*SR]**2)),np.sqrt(np.mean(b[:SR]**2)))
