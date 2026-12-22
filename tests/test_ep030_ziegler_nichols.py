import math
import unittest
from src.produccion.temas import ziegler_nichols as m
from src.produccion.temas import ziegler_nichols_video as v
from src.produccion.temas.revision import wrap


class TestZN(unittest.TestCase):
    def test_escalon_tangente_y_unidades(self):
        self.assertEqual(m.escalon(m.L),0)
        self.assertEqual(m.escalon(200),m.K*m.PASO)
        self.assertAlmostEqual(m.escalon(m.L+1e-6)/1e-6,m.K*m.PASO/m.T,places=6)
        self.assertAlmostEqual(m.escalon(m.L+m.T),m.K*m.PASO*(1-math.exp(-1)))

    def test_ganancia_y_periodo_criticos(self):
        self.assertAlmostEqual(m.WU*m.L+math.atan(m.WU*m.T),math.pi,places=12)
        self.assertAlmostEqual(m.KU*m.K/math.sqrt(1+(m.T*m.WU)**2),1,places=12)
        self.assertAlmostEqual(m.oscilacion(m.PU),1)
        self.assertAlmostEqual(m.oscilacion(m.PU/2),-1)

    def test_formulas_y_convergencia_numerica(self):
        self.assertEqual(m.CURVA,m.Ajuste(3,2,.5))
        self.assertAlmostEqual(m.ULTIMA.kp,.6*m.KU)
        self.assertAlmostEqual(m.ULTIMA.ti,m.PU/2)
        self.assertAlmostEqual(m.ULTIMA.td,m.PU/8)
        for ajuste in (m.CURVA,m.ULTIMA):
            self.assertAlmostEqual(ajuste.ki*ajuste.ti,ajuste.kp)
            self.assertAlmostEqual(ajuste.kd/ajuste.td,ajuste.kp)
            a,b=m.respuesta(ajuste),m.respuesta(ajuste,.0025)
            p,t=m.mediciones(a);p2,t2=m.mediciones(b,.0025)
            self.assertAlmostEqual(a[-1],1,places=3)
            self.assertLess(abs(p-p2),.003)
            self.assertLess(abs(t-t2),.03)
            self.assertTrue(1.5<p<1.7)

    def test_visual_y_cobertura(self):
        self.assertEqual(len(v.CUES),len(v.HEAD))
        self.assertEqual(v.DURATION,78)
        for j,c in enumerate(v.CUES):
            self.assertEqual(v.frame(6*j+3).size,(1080,1920))
            self.assertLessEqual(len(wrap(c[2],780,42)),4)

    def test_metodos_separados(self):
        self.assertTrue(all("Método 1" in v.HEAD[i][0] for i in range(1,5)))
        self.assertTrue(all("Método 2" in v.HEAD[i][0] for i in range(5,9)))
        self.assertIn("CURVA DE REACCIÓN",v.HEAD[4][1])
        self.assertIn("GANANCIA ÚLTIMA",v.HEAD[8][1])
        self.assertTrue(v.HEAD[10][0].startswith("Ahora: comparación"))
