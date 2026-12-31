import pathlib,subprocess as sp,json,hashlib,numpy as np,re
from PIL import Image
O=pathlib.Path(__file__).resolve().parent; final=O/'EP086_V3_MASTER.mp4'; prev=O/'EP086_V3_MASTER_PRE_SUBTITLE_FIX.mp4'
def ah(p):return sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
assert ah(final)==ah(prev)
q=json.loads((O/'QA_FINAL_PRELIM.json').read_text());vis=json.loads((O/'QA_FINAL_VISUAL.json').read_text());asr=json.loads((O/'QA_AAC_ASR_PRE_SUBTITLE_FIX.json').read_text())
assert len(asr)==6 and '0,20 y 0,15 metros' in asr[5]['decoded_AAC_ASR'] and '5 centímetros' in asr[1]['decoded_AAC_ASR'] and 'máximo 35' in asr[1]['decoded_AAC_ASR'] and '90 grados positivos o negativos' in asr[2]['decoded_AAC_ASR']
assert 'cuadrante y la rama' in asr[3]['decoded_AAC_ASR'];assert q['probe']['streams'][0]['nb_frames']=='1518'
raw=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(final),'-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(1920,1080,3)
cover=np.asarray(Image.open(O/'EP086_PORTADA_FRAME0.png').convert('RGB'));assert np.array_equal(raw,cover)
tags=re.findall(r'#\w+', (O/'CAPTION.txt').read_text());assert len(tags)==len(set(tags))==10
assert all(a['end']<=b['start']+.005 for a,b in zip(q['subtitles'],q['subtitles'][1:]))
vis['status']='PASS';vis['manual_review']='22 muestras revisadas: ninguna superposición de información esencial, sin recortes. Los fundidos/transiciones originales aprobados se conservan.'
vis['cover_exact_pixels']=True
(O/'QA_FINAL_VISUAL.json').write_text(json.dumps(vis,ensure_ascii=False,indent=2))
q['status']='PASS';q['voice']='Orpheus Rioplatense 1795 male, GGUF/SNAC SHA exactos; 6/6 ASR semántico; signos, acentos y unidades abreviadas equivalentes. En AAC se corrigió automáticamente la variante ASR en/el máximo; cifras, condiciones y conceptos intactos.'
q['aac_packet_sha256']=ah(final).split('=')[1];q['aac_unchanged_vs_reviewed']=True;q['aac_review']=asr;q['visual_review']=vis;q['music']='PASS origen CC0/archivo local/hash/corte y RMS, CLAP previo sobre corte idéntico; no verificación auditiva humana';q['publication']='NO PUBLICADO, preparado para calendario autorizado'
q['caption_hashtags']=10
(O/'QA_FINAL_EP086.json').write_text(json.dumps(q,ensure_ascii=False,indent=2))
print('FINAL PASS',hashlib.sha256(final.read_bytes()).hexdigest(),vis['max_cps'],q['aac_mix_correlation'],q['aac_peak'],ah(final))
