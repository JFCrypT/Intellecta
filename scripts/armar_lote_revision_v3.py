"""Compila la vista previa v3 exclusivamente, preservando manifiestos históricos."""
import argparse
import hashlib
import json
from pathlib import Path

import fitz
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT / 'docs/APROBACION_VISUAL_LOTES_20261224_v2.json'
NEW = ROOT / 'docs/APROBACION_VISUAL_LOTES_20261224_v3.json'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check_image(pdf, page, path):
    pix = fitz.Pixmap(pdf, pdf.get_page_images(page)[0][0])
    decoded = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    with Image.open(path) as source:
        assert ImageChops.difference(source.convert('RGB'), decoded).getbbox() is None, path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--build', default=str(ROOT/'build/review3'))
    a = parser.parse_args()
    build = Path(a.build)
    out = build/'pdf'
    out.mkdir(parents=True, exist_ok=True)
    old = json.loads(OLD.read_text())
    cycles = {}
    nframe = nformula = nmotion = ncs = 0
    changed = []
    for cycle, previous in old['cycles'].items():
        frames, toc = [], []
        pdf = fitz.open()
        for ep in previous['episodes'] + (['CS010'] if int(cycle) == 5 else []):
            if ep.startswith('CS'):
                folder = build/ep
                mf = json.loads((ROOT/'cheatsheets'/ep/'MANIFEST_REVISION.json').read_text())
                toc.append([1, f'{ep} — ficha actualizada', len(pdf)+1])
                for f in mf['archivos']:
                    path = folder/f['nombre']
                    assert sha(path) == f['sha256'] and path.stat().st_size == f['bytes'], path
                    with Image.open(path) as im:
                        assert im.size == (1080,1350) and im.mode == 'RGB'
                        im.verify()
                    page = pdf.new_page(width=540, height=675)
                    page.insert_image(page.rect, filename=str(path))
                    frames.append(dict(episode=ep, file=path.name, sha256=f['sha256'], bytes=f['bytes']))
                    ncs += 1
                continue
            folder = build/'frames'/ep
            d = ROOT/'episodes'/ep/'produccion'
            meta = json.loads((d/'revision_didactica.json').read_text())
            qa = json.loads((folder/'QA_RENDER_v3.json').read_text())
            assert len(qa['frames']) == len(meta['scenes']), ep
            toc.append([1, ep+' — '+meta['episode_title'], len(pdf)+1])
            history = [f['sha256'] for f in previous['frames'] if f['episode']==ep]
            current = [f['sha256'] for f in qa['frames']]
            if current != history:
                changed.append(ep)
            for f in qa['frames']:
                p = folder/f['file']
                assert sha(p)==f['sha256'] and p.stat().st_size==f['bytes'], p
                with Image.open(p) as im:
                    assert im.size==(1080,1920) and im.mode=='RGB'
                    im.verify()
                page = pdf.new_page(width=540,height=960)
                page.insert_image(page.rect,filename=str(p))
                frames.append(dict(episode=ep,file=p.name,sha256=f['sha256'],bytes=f['bytes'],title=f['title']))
                nframe+=1
                nformula+=int('formula' in f['layout'])
                nmotion+=int(f['content_pixel_change'])
            (d/'FOTOGRAMAS_SHA256_v3.0.txt').write_text(''.join(f"{f['sha256']}  {f['file']}\n" for f in qa['frames']))
            (d/'QA_RENDER_v3.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
        pdf.set_toc(toc)
        pdf.set_metadata({'title':f'Intellecta — Ciclo {cycle} v3.0','subject':'Revisión visual, pendiente de aprobación','author':'Intellecta'})
        dest = out/previous['filename'].replace('_v2.pdf','_v3.pdf')
        pdf.save(dest,garbage=4,deflate=True)
        pdf.close()
        with fitz.open(dest) as reopened:
            assert len(reopened)==len(frames)
            for i,f in enumerate(frames):
                path = (build/f['episode']/f['file'] if f['episode'].startswith('CS') else build/'frames'/f['episode']/f['file'])
                check_image(reopened,i,path)
        cycles[cycle] = dict(episodes=previous['episodes']+(['CS010'] if int(cycle)==5 else []),
            filename=dest.name,pdf_sha256=sha(dest),pdf_bytes=dest.stat().st_size,pages=len(frames),
            status='candidato_pendiente_aprobacion',frames=frames,local_readback_images_exact=len(frames))
        print(dest.name,len(frames),dest.stat().st_size,flush=True)
    assert len(cycles)==12 and ncs>=7
    report=dict(version='v3.0',fecha='24/12/2026',status='candidato_pendiente_aprobacion_explicita',
        replaces='v2.0, nuevas correcciones solicitadas 24/12/2026 22:32 AR',
        video_frames=nframe,frames_with_equations=nformula,content_pixel_changes=nmotion,
        semantic_animation_verified=False,cs_plates=ncs,changed_video_ids=changed,
        unchanged_approved_cs_except=['CS010'],cycles=cycles)
    (build/'manifest_v3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    NEW.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(f'PASS: {nframe} video, {ncs} CS; {nframe+ncs} imágenes exactas; modificados: {changed}',flush=True)
if __name__=='__main__':
    main()
