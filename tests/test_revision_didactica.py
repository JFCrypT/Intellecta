"""Lote v2.0: correspondencia exacta entre escenas, fórmulas y aprobación."""
from pathlib import Path
import json,unittest
ROOT=Path(__file__).resolve().parents[1]
class RevisionDidacticaTests(unittest.TestCase):
    def test_complete_manifest(self):
        old=json.loads((ROOT/'docs/APROBACION_VISUAL_LOTES_20261224_v2.json').read_text())
        self.assertEqual((len(old['cycles']),old['video_frames'],old['cs020_plates']),(12,223,5))
        self.assertEqual(sum(c['readback_images_exact'] for c in old['cycles'].values()),228)
        m=json.loads((ROOT/'docs/APROBACION_VISUAL_LOTES_20261224_v3.json').read_text())
        self.assertEqual(len(m['cycles']),12)
        self.assertEqual(m['cs_plates'],7)
        self.assertEqual(sum(c['pages'] for c in m['cycles'].values()),m['video_frames']+7)
        self.assertEqual(sum(c['local_readback_images_exact'] for c in m['cycles'].values()),m['video_frames']+7)
        ids=[e for c in m['cycles'].values() for e in c['episodes'] if e.startswith('EP')]
        self.assertEqual(len(set(ids)),36)
        for ep in ids:
            d=ROOT/'episodes'/ep/'produccion'
            meta=json.loads((d/'revision_didactica.json').read_text())
            qa=json.loads((d/'QA_RENDER_v3.json').read_text())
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
        self.assertTrue(any(r'\sum' in k['formula'] for k in read('EP039')))
        self.assertIn('k_4',read('EP040')[3]['formula'])

    def test_content_change_ignores_legacy_progress(self):
        from PIL import Image, ImageDraw
        from src.produccion.revision_didactica import content_pixel_change
        a = Image.new("RGB", (1080, 1920))
        b = a.copy()
        ImageDraw.Draw(a).ellipse((86, 1460, 102, 1476), fill="white")
        ImageDraw.Draw(b).ellipse((908, 1460, 924, 1476), fill="white")
        for ep in ("EP009", "EP039", "EP040", "EP042", "EP046"):
            self.assertFalse(content_pixel_change(a, b, ep))
        self.assertTrue(content_pixel_change(a, b, "EP048"))
        ImageDraw.Draw(b).line((100, 600, 800, 900), fill="white", width=5)
        self.assertTrue(content_pixel_change(a, b, "EP040"))

    def test_motion_report_is_not_semantic_approval(self):
        data = json.loads((ROOT/'docs/QA_MOVIMIENTO_V2.json').read_text())
        self.assertFalse(data['semantic_animation_verified'])
        self.assertEqual(sum(map(len, data['episodes'].values())), 223)
        self.assertEqual(sum(sum(v) for v in data['episodes'].values()), data['changed'])
        self.assertEqual(data['episodes']['EP040'], [True, True, True, False, True, False, False])
        self.assertFalse(any(data['episodes']['EP042']))

    def test_v3_specific_corrections(self):
        def read(ep):
            return json.loads((ROOT/'episodes'/ep/'produccion/revision_didactica.json').read_text())
        self.assertEqual(len(read('EP050')['scenes']), 7)
        self.assertIn('micros()', (ROOT/'episodes/EP050/produccion/ejemplo_pid_integral.ino').read_text())
        self.assertIn('pequeña señal', read('EP044')['episode_title'].lower())
        self.assertIn('pequeña señal', read('EP047')['episode_title'].lower())
        self.assertTrue(any('Purdue' in s['title'] for s in read('EP025')['scenes']))
        self.assertTrue(any(r's_n' in s['formula'] for s in read('EP031')['scenes']))
        self.assertIn('t_ON', (ROOT/'cheatsheets/CS010/generar.py').read_text())
        self.assertEqual(json.loads((ROOT/'cheatsheets/CS010/MANIFEST_REVISION.json').read_text())['version'],'v1.3')
