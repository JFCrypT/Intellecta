import hashlib
import io
import unittest
from unittest.mock import Mock, patch

import numpy as np

from scripts import montar_ep002
from src.produccion.pipeline import tema_validado
from src.produccion.temas import rlc


class EP002RLC(unittest.TestCase):
    def test_guion_y_plan_canonicos(self):
        tema = tema_validado("circuitos_rc_rl_rlc")
        self.assertEqual(rlc.GUION, rlc.RAIZ / tema.guion)
        self.assertEqual(rlc.CARPETA, rlc.GUION.parent)
        self.assertEqual(len(rlc.HEAD), 14)
        self.assertEqual(len(rlc.CUES), 14)
        self.assertEqual(rlc.DURATION, 84)
        self.assertIn("en paralelo comparten tensión", rlc.CUES[12][2])

    def test_rc_y_rl_en_una_constante_de_tiempo(self):
        self.assertAlmostEqual(float(rlc.rc(rlc.R*rlc.C)), rlc.V*(1-np.exp(-1)))
        self.assertAlmostEqual(float(rlc.rl(rlc.L/rlc.R)), rlc.V/rlc.R*(1-np.exp(-1)))

    def test_rlc_subamortiguado_y_sobreamortiguado_vs_soluciones_exactas(self):
        t = np.linspace(0, 12, 1001)
        wn = 1 / np.sqrt(rlc.L * rlc.C)
        self.assertLess(rlc.R_BAJA, 2*np.sqrt(rlc.L/rlc.C))
        self.assertGreater(rlc.R_ALTA, 2*np.sqrt(rlc.L/rlc.C))
        a = rlc.R_BAJA / (2*rlc.L)
        w = np.sqrt(wn**2 - a**2)
        sub = rlc.V * (1 - np.exp(-a*t) * (np.cos(w*t) + a/w*np.sin(w*t)))
        a = rlc.R_ALTA / (2*rlc.L)
        d = np.sqrt(a**2 - wn**2)
        s1, s2 = -a+d, -a-d
        sobre = rlc.V * (1 + (s2*np.exp(s1*t) - s1*np.exp(s2*t)) / (s1-s2))
        np.testing.assert_allclose(rlc.BAJA(t)[0], sub, rtol=0, atol=1e-8)
        np.testing.assert_allclose(rlc.ALTA(t)[0], sobre, rtol=0, atol=1e-8)
        self.assertTrue(np.all(np.diff(rlc.ALTA(t)[0]) >= 0))

    def test_pista_debe_coincidir_con_hash_y_credito(self):
        datos = b"pista de prueba"
        huella = hashlib.sha256(datos).hexdigest()
        ruta = Mock()
        ruta.open.return_value = io.BytesIO(datos)
        self.assertEqual(montar_ep002.validar_pista(ruta, huella, "Música de prueba", 3.5),
                         {"sha256": huella, "credito": "Música de prueba", "inicio_s": 3.5})
        ruta.open.return_value = io.BytesIO(datos)
        with self.assertRaisesRegex(ValueError, "no coincide"):
            montar_ep002.validar_pista(ruta, "0"*64, "Música de prueba", 3.5)

    def test_credito_no_cambia_el_guion(self):
        with patch.object(rlc, "frame") as frame:
            render = montar_ep002.render_con_credito("Pista · Autor · Licencia")
            render.frame(82)
            self.assertEqual(render.CUES, rlc.CUES)
            frame.assert_called_once_with(82, credito_musica="Pista · Autor · Licencia")
