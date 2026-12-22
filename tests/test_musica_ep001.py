import io
import unittest
from unittest.mock import Mock, patch

from scripts import montar_ep001 as montaje


class MusicaEP001(unittest.TestCase):
    def resolver(self, huella, *args, **kwargs):
        ruta = Mock()
        ruta.open.return_value = io.BytesIO(b"mp3")
        with patch.object(montaje, "file_digest", return_value=Mock(hexdigest=lambda: huella)):
            return montaje.resolver_musica(ruta, *args, **kwargs)

    def test_newer_wave_default(self):
        pista = self.resolver(montaje.NUEVA_PISTA_SHA256, pista_predeterminada=True)
        self.assertEqual(pista["inicio_s"], 0.0)
        self.assertEqual(pista["credito"], "Newer Wave · Kevin MacLeod · CC BY 4.0")

    def test_electric_dreams_compatible(self):
        pista = self.resolver(montaje.HISTORICA_SHA256)
        self.assertEqual(pista["inicio_s"], 28.0)
        self.assertEqual(pista["credito"], "Electric Dreams · Scott Buckley · CC BY 4.0")
        self.assertEqual(self.resolver(montaje.HISTORICA_SHA256, inicio_s=12.5)["inicio_s"], 12.5)

    def test_no_confunde_otra_pista_con_la_predeterminada(self):
        with self.assertRaisesRegex(ValueError, "no coincide"):
            self.resolver(montaje.HISTORICA_SHA256, pista_predeterminada=True)

    def test_pista_no_identificada_necesita_credito(self):
        with self.assertRaisesRegex(ValueError, "crédito|credito"):
            self.resolver("0"*64)
        pista = self.resolver("0"*64, "Pista original · Su autora", 0.25)
        self.assertEqual((pista["credito"], pista["inicio_s"]), ("Pista original · Su autora", 0.25))

    def test_rechaza_atribucion_incorrecta_y_offset_invalido(self):
        with self.assertRaisesRegex(ValueError, "crédito no coincide"):
            self.resolver(montaje.NUEVA_PISTA_SHA256, "Otra pista")
        for inicio in (-1, float("nan"), float("inf")):
            with self.subTest(inicio=inicio), self.assertRaisesRegex(ValueError, "no negativo"):
                self.resolver(montaje.NUEVA_PISTA_SHA256, inicio_s=inicio)

    def test_render_atribuye_solo_la_pista_seleccionada(self):
        with patch.object(montaje.pid, "frame") as frame:
            render = montaje.render_con_credito("Nombre correcto")
            render.frame(67)
            frame.assert_called_once_with(67, credito_musica="Nombre correcto")
            self.assertEqual(render.CUES, montaje.pid.CUES)
