"""Regresiones específicas del montaje EP001."""
import unittest

import numpy as np

from src.audio.musica import mezclar
from src.produccion.temas import pid


class EP001ValidacionRemota(unittest.TestCase):
    def test_mezcla_externa_atenua_bajo_voz(self):
        sr = 24000
        t = np.arange(4 * sr) / sr
        voz = np.zeros(len(t), dtype=np.float32)
        voz[sr:2*sr] = .15 * np.sin(2*np.pi*220*t[sr:2*sr])
        pista = .1 * np.sin(2*np.pi*440*t).astype(np.float32)
        mezcla, musica = mezclar(voz, sr, pista)
        rms = lambda x: float(np.sqrt(np.mean(x*x)))
        self.assertGreater(rms(musica[55*sr//100:75*sr//100]),
                           2.5*rms(musica[125*sr//100:175*sr//100]))
        self.assertAlmostEqual(float(musica[0]), 0.0)
        self.assertLess(float(np.max(np.abs(mezcla))), 1.0)
        with self.assertRaises(ValueError):
            mezclar(voz, sr, pista[:-1])

    def test_comparacion_con_misma_condicion_inicial(self):
        np.testing.assert_allclose(pid.O(0), pid.C(0))
        self.assertGreater(np.rad2deg(pid.O(.7)[2]), 70)
        self.assertLess(abs(np.rad2deg(pid.C(.7)[2])), 1)
        self.assertLess(abs(np.rad2deg(pid.C(12)[2])), .1)
        self.assertGreater(abs(pid.C(12)[0]), 1)

