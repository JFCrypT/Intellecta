import json
from fractions import Fraction
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import numpy as np

from scripts import verificar_asr_video as asr


class ASRVideo(unittest.TestCase):
    def setUp(self):
        self.plan = [
            {"indice": 1, "inicio_cuadro": 0, "fin_cuadro": 30,
             "voz_inicio_s": .12, "voz_fin_s": .92, "texto": "Medimos el ángulo."},
            {"indice": 2, "inicio_cuadro": 30, "fin_cuadro": 60,
             "voz_inicio_s": 1.25, "voz_fin_s": 1.9, "texto": "Escuchá los dos."},
        ]
        self.audio = np.zeros(2 * asr.SR, dtype=np.float32)
        self.modelo = Mock()
        self.modelo.transcribe.side_effect = [
            ([SimpleNamespace(text=texto)], None)
            for texto in ("Me dimos el ángulo.", "Escucha los dos.")
        ]

    def test_separacion_no_es_wer_cero(self):
        x = asr.evaluar(self.modelo, self.audio, self.plan, 30)
        self.assertEqual(x["ediciones"], 2)
        self.assertEqual(x["wer_normalizado"], 2 / 6)
        self.assertEqual(x["ediciones_caracteres_sin_espacios"], 0)
        self.assertEqual(x["escenas_exactas_por_palabras"], 1)
        self.assertEqual(x["escenas_coincidencia_caracteres_sin_espacios"], 2)
        self.assertFalse(x["publicacion_permitida"])

    def test_recorte_con_margen_sin_rebasar_audio(self):
        asr.evaluar(self.modelo, self.audio, self.plan, Fraction(30),
                    escenas=[2], recorte_voz=True)
        clip = self.modelo.transcribe.call_args.args[0]
        self.assertEqual(len(clip), 13600)
        self.assertFalse(self.modelo.transcribe.call_args.kwargs["vad_filter"])

    def test_rechaza_plan_desalineado(self):
        self.plan[1]["inicio_cuadro"] = 31
        with self.assertRaisesRegex(ValueError, "no consecutivos"):
            asr.validar_plan(self.plan, 30)

    def test_rechaza_voz_fuera_del_intervalo(self):
        self.plan[0]["voz_fin_s"] = 1.5
        with self.assertRaisesRegex(ValueError, "no está dentro"):
            asr.validar_plan(self.plan, 30)

    def test_rechaza_cuadros_erroneos_y_escenas_repetidas(self):
        with self.assertRaisesRegex(ValueError, "no coincide"):
            asr.validar_plan(self.plan, 30, cuadros_video=100)
        with self.assertRaisesRegex(ValueError, "índices únicos"):
            asr.evaluar(self.modelo, self.audio, self.plan, 30, escenas=[1, 1])

    def test_rechaza_duracion_de_video_inconsistente(self):
        with self.assertRaisesRegex(ValueError, "Duración"):
            asr.evaluar(self.modelo, self.audio[:-asr.SR], self.plan, 30)

    def test_fps_de_flujo_real(self):
        data = {"streams": [{"r_frame_rate": "30000/1001", "avg_frame_rate": "30000/1001",
                             "nb_frames": "1500"}]}
        with patch.object(asr.subprocess, "check_output", return_value=json.dumps(data).encode()):
            self.assertEqual(asr.abrir_video("final.mp4"), (Fraction(30000, 1001), 1500))

    def test_rechaza_cadencia_inconsistente(self):
        data = {"streams": [{"r_frame_rate": "30/1", "avg_frame_rate": "25/1"}]}
        with patch.object(asr.subprocess, "check_output", return_value=json.dumps(data).encode()):
            with self.assertRaisesRegex(ValueError, "constante"):
                asr.abrir_video("final.mp4")
