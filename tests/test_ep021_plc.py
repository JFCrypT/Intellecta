import unittest
from unittest.mock import patch

from PIL import Image, ImageDraw

from src.produccion.temas import plc


class EP021PLC(unittest.TestCase):
    def test_guion_y_estados_fisicos(self):
        self.assertEqual(len(plc.CUES), len(plc.HEAD))
        self.assertEqual(plc.DURATION, 72)
        self.assertEqual(plc.ST, "Valvula := NOT NivelAlto AND (NivelBajo OR Valvula);")
        self.assertEqual([plc.sensores(level) for _, level, _ in plc.CASOS],
                         [(1, 0), (0, 0), (0, 1), (0, 0)])
        self.assertNotIn("pulsador", " ".join(x[2] for x in plc.CUES).lower())

    def test_histeresis_y_alto_prioritario(self):
        for previous in (0, 1):
            self.assertEqual(plc.calcular(1, 0, previous), 1)
            self.assertEqual(plc.calcular(0, 0, previous), previous)
            self.assertEqual(plc.calcular(0, 1, previous), 0)
            # Diagnóstico lógico: nunca se presenta como una zona física.
            self.assertEqual(plc.calcular(1, 1, previous), 0)

    def test_nivel_alto_copia_calculo_y_salida_retenida(self):
        self.assertEqual(plc.estado(7, .25)[:4], ((0, 1), (0, 0), 1, 1))
        self.assertEqual(plc.estado(7, .59)[:4], ((0, 1), (0, 1), 1, 1))
        self.assertEqual(plc.estado(7, .80)[:4], ((0, 1), (0, 1), 0, 1))
        self.assertEqual(plc.estado(7, .95)[:4], ((0, 1), (0, 1), 0, 0))

    def test_salida_no_se_adelanta_al_scan(self):
        self.assertEqual([plc.estado(4, x)[3] for x in (.15, .45, .78)], [0, 0, 1])

    def test_lectura_no_modifica_la_salida(self):
        self.assertEqual(plc.estado(3, .3)[:4], ((1, 0), (0, 0), 0, 0))
        self.assertEqual(plc.estado(3, .7)[:4], ((1, 0), (1, 0), 0, 0))

    def test_tabla_termina_en_mismo_nivel_con_estado_distinto(self):
        self.assertEqual(plc.estado(11, .30)[:4], ((0, 0), (0, 0), 1, 1))
        self.assertEqual(plc.estado(11, .9999)[:4], ((0, 0), (0, 0), 0, 0))

    def test_nivel_alto_y_crecimiento_hasta_cerrar(self):
        def level(t):
            return plc.nivel_tanque(7, t)
        self.assertLess(level(.19), plc.NIVEL_MAX)
        self.assertAlmostEqual(level(.2), plc.NIVEL_MAX)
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
        self.assertEqual(colors(.15), [off, off, on])
        self.assertEqual(colors(.3), [off, on, on])
        self.assertEqual(colors(.8), [off, on, on])
        self.assertEqual(colors(.95), [off, on, off])
