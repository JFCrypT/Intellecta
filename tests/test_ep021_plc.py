import unittest
from unittest.mock import patch

from PIL import Image, ImageDraw

from src.produccion.temas import plc


class EP021PLC(unittest.TestCase):
    def test_guion_y_tabla(self):
        self.assertEqual(len(plc.CUES), len(plc.HEAD))
        self.assertEqual(plc.DURATION, 72)
        self.assertEqual(plc.TRUTH, ((0, 0, 0), (0, 1, 0),
                                     (1, 0, 0), (1, 1, 1)))
        self.assertEqual(plc.ST, "Valvula := Solicitud AND NivelOK;")

    def test_copia_calculo_salida_retenida(self):
        self.assertEqual(plc.estado(7, .25)[:4], ((1, 0), (1, 1), 1, 1))
        self.assertEqual(plc.estado(7, .59)[:4], ((1, 0), (1, 0), 1, 1))
        self.assertEqual(plc.estado(7, .80)[:4], ((1, 0), (1, 0), 0, 1))
        self.assertEqual(plc.estado(7, .95)[:4], ((1, 0), (1, 0), 0, 0))

    def test_salida_no_se_adelanta_al_scan(self):
        self.assertEqual([plc.estado(4, x)[3] for x in (.15, .45, .78)], [0, 0, 1])

    def test_lectura_no_modifica_la_salida(self):
        self.assertEqual(plc.estado(3, .3)[:4], ((1, 1), (0, 1), 0, 0))
        self.assertEqual(plc.estado(3, .7)[:4], ((1, 1), (1, 1), 0, 0))

    def test_tabla_termina_en_pregunta(self):
        self.assertEqual(plc.estado(11, .9999)[:4], ((1, 0), (1, 0), 0, 0))

    def test_nivel_corta_permiso_y_crece_hasta_cerrar(self):
        def level(t):
            physical, _, _, valve, _ = plc.estado(7, t)
            return plc.nivel_tanque(7, t, physical, valve)

        self.assertLess(level(.19), plc.NIVEL_LIMITE)
        self.assertAlmostEqual(level(.2), plc.NIVEL_LIMITE)
        self.assertGreater(level(.8), level(.21))
        self.assertEqual(level(.84), level(.98))

    def test_led_fisico_di1_no_confunde_copia_y_do0(self):
        def colors(t):
            physical, _, _, valve, _ = plc.estado(7, t)
            image = Image.new("RGB", (1080, 852))
            with patch.object(plc, "txt"):
                plc._equipo_plc(ImageDraw.Draw(image), physical, valve)
            return [image.getpixel(xy) for xy in ((449, 631), (449, 708), (631, 666))]

        on, off = (154, 243, 174), (60, 74, 81)
        self.assertEqual(colors(.15), [on, on, on])
        self.assertEqual(colors(.3), [on, off, on])
        self.assertEqual(colors(.8), [on, off, on])
        self.assertEqual(colors(.95), [on, off, off])
