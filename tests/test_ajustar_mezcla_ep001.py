import unittest

import numpy as np

from scripts import ajustar_mezcla_ep001 as ajuste


class AjustarMezclaEP001(unittest.TestCase):
    def test_recombina_sin_modificar_stems_originales(self):
        voz = np.array([.2, .1, -.2], dtype=np.float32)
        musica = np.array([.05, -.05, .04], dtype=np.float32)
        mezcla, fondo, escala = ajuste.atenuar_mezcla(voz, musica, .87)
        np.testing.assert_allclose(fondo, musica * .87)
        np.testing.assert_allclose(mezcla - fondo, voz, atol=1e-7)
        self.assertEqual(escala, 1)
        np.testing.assert_allclose(musica, [.05, -.05, .04])

    def test_escala_voz_y_musica_por_el_mismo_factor_si_hay_pico(self):
        voz = np.array([.9, -.2], dtype=np.float32)
        musica = np.array([.3, .05], dtype=np.float32)
        mezcla, fondo, escala = ajuste.atenuar_mezcla(voz, musica, .87)
        self.assertLess(escala, 1)
        self.assertAlmostEqual(float(max(abs(mezcla))), .88, places=6)
        np.testing.assert_allclose(mezcla - fondo, voz * escala, atol=1e-7)

    def test_rechaza_entradas_incompatibles(self):
        for v, m, g in [([.1], [.1, .2], .87), ([.1], [float("nan")], .87),
                        ([.1], [.2], 1.5), ([.1], [.2], 0)]:
            with self.subTest(voz=v, musica=m, ganancia=g), self.assertRaises(ValueError):
                ajuste.atenuar_mezcla(v, m, g)

    def test_comando_conserva_imagen_y_usa_objetivo_aprobado(self):
        cmd = ajuste.comando_ffmpeg("original.mp4", "mezcla.wav", "nuevo.mp4",
                                    ajuste.OBJETIVO_PICO_DBTP)
        self.assertIn("copy", cmd)
        self.assertIn("loudnorm=I=-16:TP=-2.0:LRA=7", cmd)
        self.assertIn("0:v:0", cmd)
        self.assertIn("1:a:0", cmd)
        with self.assertRaisesRegex(ValueError, "pico"):
            ajuste.comando_ffmpeg("original.mp4", "mezcla.wav", "nuevo.mp4", 1)
