import unittest
from src.voz.orpheus import BASE, RANGO, VOZ, distribuir


class TestOrpheus(unittest.TestCase):
    def test_identidad_masculina(self):
        self.assertEqual(VOZ, "male")

    def test_distribucion(self):
        tokens = [BASE + RANGO * i + i for i in range(7)]
        self.assertEqual(distribuir(tokens), [[0], [1, 4], [2, 3, 5, 6]])

    def test_incompleto(self):
        with self.assertRaises(ValueError):
            distribuir([BASE])

    def test_codigo_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            distribuir([BASE] * 7)

    def test_dos_grupos(self):
        tokens = [BASE + RANGO * i + i for i in range(7)] * 2
        self.assertEqual(distribuir(tokens), [[0, 0], [1, 4, 1, 4], [2, 3, 5, 6]*2])
