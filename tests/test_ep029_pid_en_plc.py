from math import exp
import unittest

from src.produccion.temas import pid_horno as m
from src.produccion.temas import plc_pid_video as v


class EP029PID(unittest.TestCase):
    def test_guion_temporizado(self):
        self.assertEqual(len(v.CUES), len(v.HEAD))
        self.assertEqual(len(v.CUES), 12)
        self.assertEqual(v.DURATION, 72)

    def test_planta_con_retencion_exacta(self):
        rows = m.simular()
        self.assertEqual(len(rows), 301)
        for a, b in zip(rows, rows[1:]):
            eq = m.AMBIENTE + m.GANANCIA_TERMICA * a.salida
            self.assertAlmostEqual(b.temperatura, eq + (a.temperatura-eq)*exp(-m.TS/m.TAU))
            self.assertAlmostEqual(b.t-a.t, m.TS)
            self.assertTrue(0 <= a.salida <= 100)

    def test_derivada_no_salta_con_consigna(self):
        self.assertEqual(m.paso_pid(20, 20, 0, 80)[3], 0)
        self.assertEqual(m.paso_pid(20, 20, 0, 90)[3], 0)
        self.assertLess(m.paso_pid(21, 20, 0, 80)[3], 0)
        self.assertGreater(m.paso_pid(19, 20, 0, 80)[3], 0)

    def test_integracion_en_ambos_limites(self):
        self.assertEqual(m.paso_pid(20, 20, 0, 80)[2:], (0, 0.0, True))
        self.assertTrue(m.paso_pid(100, 100, 0, 80)[4])
        self.assertFalse(m.paso_pid(81, 81, 110, 80)[4])
        self.assertLess(m.paso_pid(81, 81, 110, 80)[2], 110)
        self.assertFalse(m.paso_pid(79, 79, -10, 80)[4])
        self.assertGreater(m.paso_pid(79, 79, -10, 80)[2], -10)

    def test_ambas_respuestas_estables_en_este_ensayo(self):
        con, sin = m.simular(), m.simular(anti=False)
        self.assertAlmostEqual(max(x.temperatura for x in con), 80.12685144, places=5)
        self.assertAlmostEqual(max(x.temperatura for x in sin), 88.76346107, places=5)
        for seq in (con,sin):
            self.assertAlmostEqual(seq[-1].temperatura, m.CONSIGNA, places=3)
            self.assertAlmostEqual(seq[-1].salida, 60., places=3)

    def test_duracion_invalida(self):
        for ts in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                m.simular(ts=ts)
