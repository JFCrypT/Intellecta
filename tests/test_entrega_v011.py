import json
from pathlib import Path
import tempfile
import unittest
from scripts.unificar_episodios import migrar

ROOT = Path(__file__).resolve().parents[1]

class EntregaV011(unittest.TestCase):
    def test_29_guiones(self):
        for n in range(1,30):
            d=ROOT/'episodes'/f'EP{n:03}'/'produccion'
            self.assertTrue((d/'guion.md').is_file() or (d/'guion.srt').is_file(), n)

    def test_musica_candidata(self):
        filas=json.loads((ROOT/'docs/catalogo_musical.json').read_text())
        self.assertGreaterEqual(len({(x['autor'],x['titulo']) for x in filas}),10)
        self.assertTrue(all(not x['aprobada'] and x['archivo'] is None for x in filas))

    def test_migrar_conflicto(self):
        with tempfile.TemporaryDirectory() as tmp:
            r=Path(tmp)
            a=r/'audiovisuales/EP001/v0.8/media/video.mp4'
            b=r/'episodes/EP001/versiones/v0.8/media/video.mp4'
            for p,data in ((a,b'original'),(b,b'diferente')):
                p.parent.mkdir(parents=True); p.write_bytes(data)
            self.assertEqual(migrar(r),1)
            self.assertEqual(b.read_bytes(),b'diferente')
            self.assertEqual(next(b.parent.glob('*respaldo*')).read_bytes(),b'original')
            self.assertFalse((r/'audiovisuales').exists())
            self.assertEqual(migrar(r),0)
