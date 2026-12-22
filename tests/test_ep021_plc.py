import unittest

from src.produccion.temas import plc


class EP021PLC(unittest.TestCase):
    def test_guion_y_tabla(self):
        self.assertEqual(len(plc.CUES), len(plc.HEAD))
        self.assertEqual(plc.DURATION, 72)
        self.assertEqual(plc.TRUTH, ((0, 0, 0), (0, 1, 0),
                                     (1, 0, 0), (1, 1, 1)))
        self.assertEqual(plc.ST, "Luz := Pulsador AND Permiso;")

    def test_copia_calculo_salida_retenida(self):
        self.assertEqual(plc.estado(7, .25)[:4], ((0, 1), (1, 1), 1, 1))
        self.assertEqual(plc.estado(7, .59)[:4], ((0, 1), (0, 1), 1, 1))
        self.assertEqual(plc.estado(7, .80)[:4], ((0, 1), (0, 1), 0, 1))
        self.assertEqual(plc.estado(7, .95)[:4], ((0, 1), (0, 1), 0, 0))

    def test_salida_no_se_adelanta_al_scan(self):
        self.assertEqual([plc.estado(4, x)[3] for x in (.15, .45, .78)], [0, 0, 1])

    def test_lectura_no_modifica_la_salida(self):
        self.assertEqual(plc.estado(3, .3)[:4], ((1, 1), (0, 1), 0, 0))
        self.assertEqual(plc.estado(3, .7)[:4], ((1, 1), (1, 1), 0, 0))

    def test_tabla_termina_en_pregunta(self):
        self.assertEqual(plc.estado(11, .9999)[:4], ((1, 0), (1, 0), 0, 0))
