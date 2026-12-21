import unittest
import numpy as np
from src.voz.montaje import planificar, marca, FPS, SR
from src.voz.qa_transcripcion import normalizar, distancia


class TestMontaje(unittest.TestCase):
    def test_alineamiento(self):
        voz = np.full(SR, .1, dtype=np.float32)
        plan, audio = planificar([(0, 4, "Primera"), (4, 8, "Segunda")], [voz, voz])
        self.assertEqual(plan[0]["fin_cuadro"], plan[1]["inicio_cuadro"])
        self.assertEqual(len(audio), plan[-1]["fin_cuadro"] * SR // FPS)
        for p in plan:
            self.assertLessEqual(p["inicio_cuadro"]/FPS, p["voz_inicio_s"])
            self.assertLessEqual(p["voz_fin_s"], p["fin_cuadro"]/FPS)

    def test_silencio(self):
        with self.assertRaises(ValueError):
            planificar([(0, 4, "Frase")], [np.zeros(SR)])

    def test_marca(self):
        self.assertEqual(marca(61001), "00:01:01,001")

    def test_distancia(self):
        self.assertEqual(distancia(normalizar("¡Mirá, ángulo!"), normalizar("Mira angulo")), 0)
        self.assertEqual(distancia(["medir", "calcular"], ["medir", "actuar"]), 1)
