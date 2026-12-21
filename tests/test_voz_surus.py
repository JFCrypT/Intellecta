import base64
import io
import json
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

from src.voz import surus


def wav_prueba():
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as audio:
        audio.setnchannels(1)
        audio.setsampwidth(2)
        audio.setframerate(8000)
        audio.writeframes(b"\x01\x00" * 8000)
    return buffer.getvalue()


class TestSurus(unittest.TestCase):
    def test_wav_directo(self):
        datos = wav_prueba()
        self.assertEqual(surus.decodificar_wav(datos), (datos, 1.0))

    def test_wav_json(self):
        datos = wav_prueba()
        respuesta = json.dumps({
            "audio": "data:audio/wav;base64," + base64.b64encode(datos).decode()
        }).encode()
        self.assertEqual(surus.decodificar_wav(respuesta), (datos, 1.0))

    def test_respuesta_invalida(self):
        with self.assertRaises(ValueError):
            surus.decodificar_wav(b'{"error":"sin audio"}')

    def test_presupuesto_bloqueado(self):
        with patch.object(surus, "solicitud") as solicitud:
            with self.assertRaises(RuntimeError):
                surus.muestra(False)
            solicitud.assert_not_called()

    def test_catalogo_y_cache(self):
        catalogo = json.dumps({"data": [{"name": surus.MODELO}]}).encode()
        with tempfile.TemporaryDirectory() as tmp:
            destino = Path(tmp) / "muestra.wav"
            with patch.object(surus, "solicitud", side_effect=[catalogo, wav_prueba()]) as solicitud:
                ruta, duracion, nueva = surus.muestra(True, destino)
                self.assertEqual((ruta, duracion, nueva), (destino, 1.0, True))
                self.assertEqual(solicitud.call_args_list[-1].args[0], "/audio/speech")
                self.assertEqual(solicitud.call_args_list[-1].args[1]["voice"], "female")
                self.assertEqual(surus.muestra(True, destino), (destino, 1.0, False))
                self.assertEqual(solicitud.call_count, 2)

    def test_modelo_no_disponible(self):
        with tempfile.TemporaryDirectory() as tmp:
            destino = Path(tmp) / "muestra.wav"
            with patch.object(surus, "solicitud", return_value=b'{"data":[]}') as solicitud:
                with self.assertRaises(RuntimeError):
                    surus.muestra(True, destino)
                self.assertEqual(solicitud.call_count, 1)
                self.assertFalse(destino.exists())


if __name__ == "__main__":
    unittest.main()
