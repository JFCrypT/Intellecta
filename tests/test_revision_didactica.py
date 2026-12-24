"""Lote v2.0: correspondencia exacta entre escenas, fórmulas y aprobación."""
from pathlib import Path
import json,unittest
ROOT=Path(__file__).resolve().parents[1]
class RevisionDidacticaTests(unittest.TestCase):
    def test_complete_manifest(self):
        m=json.loads((ROOT/'docs/APROBACION_VISUAL_LOTES_20261224_v2.json').read_text())
        self.assertEqual((len(m['cycles']),m['video_frames'],m['cs020_plates']),(12,223,5))
        self.assertEqual(sum(c['pages'] for c in m['cycles'].values()),228)
        self.assertEqual(sum(c['readback_images_exact'] for c in m['cycles'].values()),228)
        ids=[e for c in m['cycles'].values() for e in c['episodes'] if e!='CS020']
        self.assertEqual(len(set(ids)),36)
        for ep in ids:
            d=ROOT/'episodes'/ep/'produccion'
            meta=json.loads((d/'revision_didactica.json').read_text())
            qa=json.loads((d/'QA_RENDER_v2.json').read_text())
            self.assertTrue(meta['episode_title'])
            self.assertEqual(len(meta['scenes']),len(qa['frames']))
            manifest=[f for c in m['cycles'].values() for f in c['frames'] if f['episode']==ep]
            self.assertEqual([f['sha256'] for f in manifest],[f['sha256'] for f in qa['frames']])
            for s,f in zip(meta['scenes'],qa['frames']):
                self.assertTrue(s['title'] and s['definition'] and s['application'])
                self.assertEqual(s['title'],f['title'])
                self.assertGreaterEqual(f['layout']['title']['font_px'],44)
                self.assertGreaterEqual(f['layout']['definition']['font_px'],30)
                self.assertGreaterEqual(f['layout']['application']['font_px'],29)
                if s['formula']:
                    self.assertGreaterEqual(f['layout']['formula']['scale'],0.54)
    def test_key_requested_topics(self):
        def read(ep):return json.loads((ROOT/'episodes'/ep/'produccion/revision_didactica.json').read_text())['scenes']
        modes=read('EP042')
        for i,mode in enumerate(('ECB','CBC','CFB','OFB','CTR','GCM'),1):
            self.assertIn(mode,modes[i]['title']);self.assertTrue(modes[i]['formula'])
        self.assertIn(r'\int',read('EP039')[0]['formula'])
        self.assertIn(r'\sum',read('EP039')[3]['formula'])
        self.assertIn('k_4',read('EP040')[3]['formula'])
