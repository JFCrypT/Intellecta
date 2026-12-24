"""Generar PDFs de revisión de los doce ciclos. No produce ni publica videos."""
import argparse, hashlib, json
from pathlib import Path
from PIL import Image, ImageChops
import fitz
ROOT=Path(__file__).resolve().parents[1]
OLD=ROOT/'docs/APROBACION_VISUAL_LOTES_20261224.json'
SLUGS=['Modos_AES_Fourier_Euler_RK4','PWM_IT_OT','SCADA_Infraestructura_Lean','ICS_Segmentacion_Protocolos','Safety_Circuitos_Lorenz','Kalman_Muestreo_Busqueda','Gradiente_Newton_Laplace','P_NP_Hodge_Yang_Mills','Poincare_Filtros_Bloques','Sistemas_Bode_BJT','Z_MLKEM_MOSFET','Rectangulos_Trapecios_Simpson_PID']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--build',default=str(ROOT/'build/review_v2'));parser.add_argument('--write-manifests',action='store_true');a=parser.parse_args()
    build=Path(a.build); out=build/'pdf';out.mkdir(parents=True,exist_ok=True)
    previous=json.loads(OLD.read_text()); cycles={}; nframe=nformula=nmotion=0
    for cycle,old in previous['cycles'].items():
        frames=[]; pdf=fitz.open(); toc=[]; names=[]
        for episode in old['episodes']:
            if episode=='CS020':continue
            d=ROOT/'episodes'/episode/'produccion'; meta=json.loads((d/'revision_didactica.json').read_text())
            folder=build/'frames'/episode; qa=json.loads((folder/'QA_RENDER_v2.json').read_text())
            assert len(qa['frames'])==len(meta['scenes']),episode
            toc.append([1,episode+' — '+meta['episode_title'],len(pdf)+1])
            names.append(meta['episode_title'])
            for f in qa['frames']:
                p=folder/f['file']; assert sha(p)==f['sha256']
                im=Image.open(p); assert im.size==(1080,1920) and im.mode=='RGB';im.verify()
                page=pdf.new_page(width=540,height=960);xref=page.insert_image(page.rect,filename=str(p))
                pix=fitz.Pixmap(pdf,pdf.get_page_images(len(pdf)-1)[0][0]);orig=Image.open(p).convert('RGB'); extracted=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
                assert ImageChops.difference(orig,extracted).getbbox() is None,(episode,f['file'])
                frames.append({'episode':episode,'file':p.name,'sha256':f['sha256'],'bytes':p.stat().st_size,'title':f['title']})
                nframe+=1;nformula+=int('formula' in f['layout']);nmotion+=int(f['visual_motion'])
            if a.write_manifests:
                (d/'FOTOGRAMAS_SHA256_v2.0.txt').write_text(''.join(f"{f['sha256']}  {f['file']}\n" for f in qa['frames']))
                (d/'QA_RENDER_v2.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
        if cycle=='12':
            names.append('CS020 Integración numérica')
            toc.append([1,'CS020 — Integración numérica',len(pdf)+1]); d=ROOT/'cheatsheets/CS020'
            mf=json.loads((d/'MANIFEST_REVISION.json').read_text())
            for p in sorted((build/'CS020').glob('CS020_*.png')):
                expected=next(x for x in mf['archivos'] if x['nombre']==p.name)
                assert sha(p)==expected['sha256'] and p.stat().st_size==expected['bytes']
                im=Image.open(p);assert im.size==(1080,1350);im.verify()
                page=pdf.new_page(width=540,height=675);page.insert_image(page.rect,filename=str(p))
                pix=fitz.Pixmap(pdf,pdf.get_page_images(len(pdf)-1)[0][0]);orig=Image.open(p).convert('RGB');extracted=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
                assert ImageChops.difference(orig,extracted).getbbox() is None
                frames.append({'episode':'CS020','file':p.name,'sha256':sha(p),'bytes':p.stat().st_size})
            assert len([f for f in frames if f['episode']=='CS020'])==5
        pdf.set_toc(toc);pdf.set_metadata({'title':f'Intellecta — Ciclo {int(cycle):02d} v2.0','subject':'Revisión visual didáctica, sin aprobar','author':'Intellecta'})
        dest=out/f'Ciclo_{int(cycle):02d}_{SLUGS[int(cycle)-1]}_v2.pdf'
        pdf.save(dest,garbage=4,deflate=True);pdf.close()
        reopened=fitz.open(dest);assert len(reopened)==len(frames)
        for i,f in enumerate(frames):
            p=(build/'CS020'/f['file'] if f['episode']=='CS020' else build/'frames'/f['episode']/f['file'])
            pix=fitz.Pixmap(reopened,reopened.get_page_images(i)[0][0])
            assert ImageChops.difference(Image.open(p).convert('RGB'),Image.frombytes('RGB',[pix.width,pix.height],pix.samples)).getbbox() is None
        reopened.close()
        cycles[cycle]={'episodes':old['episodes'],'topics':names,'filename':dest.name,'pdf_sha256':sha(dest),'pdf_bytes':dest.stat().st_size,'pages':len(frames),'status':'candidato_pendiente_aprobacion','frames':frames}
        print(dest.name,len(frames),dest.stat().st_size,flush=True)
    assert nframe==223 and len(cycles)==12
    report={'version':'v2.0','fecha':'24/12/2026','status':'candidato_pendiente_aprobacion_explicita','replaces':'v1.0 rechazada por el propietario el 24/12/2026 19:42 AR','notes':'36 videos + CS020, sin narración final ni publicación. Las fichas preaprobadas sin cambios no requieren nueva aprobación. Cada PDF contiene las imágenes originales exactas, verificación al reabrir 228/228.','video_frames':nframe,'frames_with_equations':nformula,'visual_changes_detected':nmotion,'cs020_plates':5,'cycles':cycles}
    (build/'manifest_v2.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    if a.write_manifests:(ROOT/'docs/APROBACION_VISUAL_LOTES_20261224_v2.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(f'PASS: {nframe} video, {nformula} fórmulas, 5 CS020; 228 imágenes exactas',flush=True)
if __name__=='__main__':main()
