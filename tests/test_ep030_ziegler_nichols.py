import math
import unittest
from src.produccion.temas import ziegler_nichols as m
from src.produccion.temas import ziegler_nichols_video as v
from src.produccion.temas.revision import wrap

class TestZN(unittest.TestCase):
    def test_curva_s_tangente(self):
        self.assertEqual(m.escalon(0),0)
        self.assertAlmostEqual(m.escalon(30),1,places=8)
        self.assertAlmostEqual((m.escalon(2+1e-5)-m.escalon(2-1e-5))/2e-5,m.PENDIENTE,places=8)
        self.assertAlmostEqual(m.escalon(2)+m.PENDIENTE*(m.L-2),0)
        self.assertAlmostEqual(m.escalon(2)+m.PENDIENTE*(m.L+m.T-2),1)
    def test_frontera_y_periodo(self):
        s=1j*m.WU
        self.assertAlmostEqual(abs(s**3+6*s*s+11*s+6*(1+m.KU)),0,places=10)
        self.assertEqual(len(m.PICOS),5)
        self.assertAlmostEqual(m.TU,2*math.pi/m.WU)
        self.assertLess(abs(m.TU_MEDIDO-m.TU),m.DT)
        self.assertLess(abs(m.ensayo_p(6,30)-6/7),1e-4)
        self.assertGreater(max(m.YS[-800:])-min(m.YS[-800:]),1)
    def test_reglas_ogata_y_conversion(self):
        self.assertAlmostEqual(m.CURVA.kp,1.2*m.T/m.L)
        self.assertAlmostEqual(m.CURVA.ti,2*m.L)
        self.assertAlmostEqual(m.CURVA.td,.5*m.L)
        self.assertAlmostEqual(m.ULTIMA.kp,.6*m.KU)
        self.assertAlmostEqual(m.ULTIMA.ti,m.TU_MEDIDO/2)
        self.assertAlmostEqual(m.ULTIMA.td,m.TU_MEDIDO/8)
        self.assertAlmostEqual(m.ULTIMA.ki,1.2*m.KU/m.TU_MEDIDO)
        self.assertAlmostEqual(m.ULTIMA.kd,.075*m.KU*m.TU_MEDIDO)
        for r in (m.CURVA,m.ULTIMA):
            self.assertAlmostEqual(r.ki*r.ti,r.kp)
            self.assertAlmostEqual(r.kd/r.td,r.kp)
    def test_visual_y_cobertura(self):
        self.assertEqual(len(v.CUES),len(v.HEAD))
        self.assertEqual(v.DURATION,84)
        for j,c in enumerate(v.CUES):
            self.assertEqual(v.frame(6*j+3).size,(1080,1920))
            self.assertLessEqual(len(wrap(c[2],780,42)),4)
    def test_metodos_separados(self):
        self.assertTrue(all("Método 1" in v.HEAD[i][0] for i in range(1,5)))
        self.assertTrue(all("Método 2" in v.HEAD[i][0] for i in range(5,11)))
        self.assertIn("Ki = 0, Kd = 0",v.HEAD[5][1])
        self.assertIn("tabla 8-1",v.HEAD[3][1])
        self.assertIn("tabla 8-2",v.HEAD[8][1])

    def test_punto_centrado_reservado_a_producto(self):
        from pathlib import Path
        source=Path(v.__file__).read_text()
        lineas=[line for line in source.splitlines() if "·" in line]
        self.assertTrue(lineas)
        self.assertTrue(all("Kd·s" in line or "Kp · Td" in line for line in lineas))

    def test_fotograma_arduino(self):
        self.assertIn("Arduino UNO",v.HEAD[11][0])
        self.assertIn("Serial Plotter",v.CUES[11][2])
        self.assertEqual(v.frame(71.8).size,(1080,1920))
