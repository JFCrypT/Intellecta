import csv
import hashlib
import json
import shutil
import subprocess
import unittest
from pathlib import Path

EP = Path(__file__).resolve().parents[1] / "episodes" / "EP001"

class TestEP001(unittest.TestCase):
    def test_scientific_evidence(self):
        qa = json.loads((EP / "qa/simulacion_qa.json").read_text())
        self.assertEqual(len(qa["tests"]), 5)
        self.assertTrue(all(qa["tests"].values()))
        with (EP / "simulation/simulacion.csv").open() as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(len(rows), 701)
        self.assertAlmostEqual(float(rows[-1]["t_s"]), 7)

    def test_quarantine(self):
        state = json.loads((EP / "estado.json").read_text())
        self.assertEqual(state["state"], "cuarentena")
        self.assertFalse(state["voice_pass"])
        self.assertFalse(state["publish_allowed"])

    def test_media_integrity(self):
        video = EP / "media/Intellecta_EP001_preliminar.mp4"
        if not video.exists():
            self.skipTest("MP4 no presente: excluido de Git")
        state = json.loads((EP / "estado.json").read_text())
        self.assertEqual(video.stat().st_size, state["bytes"])
        self.assertEqual(hashlib.sha256(video.read_bytes()).hexdigest(), state["sha256"])
        if not shutil.which("ffprobe"):
            self.skipTest("FFprobe no disponible; hash comprobado")
        probe = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(video)]))
        v = next(s for s in probe["streams"] if s["codec_type"] == "video")
        a = next(s for s in probe["streams"] if s["codec_type"] == "audio")
        self.assertEqual((v["width"], v["height"], v["codec_name"], v["r_frame_rate"]), (1080, 1920, "h264", "30/1"))
        self.assertEqual(a["codec_name"], "aac")

if __name__ == "__main__":
    unittest.main()
