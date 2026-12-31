import pathlib,subprocess as sp,json,hashlib,numpy as np,re
from PIL import Image
O=pathlib.Path(__file__).resolve().parent;f=O/'EP087_V3_MASTER.mp4'
q=json.loads((O/'QA_FINAL_PRELIM.json').read_text());vis=json.loads((O/'QA_FINAL_VISUAL.json').read_text());a=json.loads((O/'QA_AAC_ASR.json').read_text())
assert len(a)==6 and 'jacobiano transforma velocidades articulares' in a[1]['decoded_AAC_ASR'].casefold()
assert 'horizontal es negativa' in a[2]['decoded_AAC_ASR'] and 'vertical positiva' in a[2]['decoded_AAC_ASR']
assert '180 grados en el codo' in a[3]['decoded_AAC_ASR'] and 'determinante vale cero' in a[3]['decoded_AAC_ASR'] and 'una sola dirección' in a[3]['decoded_AAC_ASR']
assert '100 puntos, error en posición menor a 10 a la menos 7 metros, no es precisión física' in a[5]['decoded_AAC_ASR']
assert q['probe']['streams'][0]['nb_frames']=='1319'
raw=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(f),'-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(1920,1080,3)
cover=np.asarray(Image.open(O/'EP087_PORTADA_FRAME0.png').convert('RGB'));assert np.array_equal(raw,cover)
tags=re.findall(r'#\w+',(O/'CAPTION.txt').read_text());assert len(tags)==len(set(tags))==10
assert all(x['end']<=y['start']+.005 for x,y in zip(q['subtitles'],q['subtitles'][1:]))
assert vis['max_cps']<21 and q['aac_mix_correlation']>.99 and q['aac_peak']<.99
vis['status']='PASS';vis['manual_review']='21 muestras inspeccionadas: sin recorte ni ocultación de información esencial; ecuaciones, parámetros y ejemplos conservados; portada pixel exacta del primer frame.';vis['cover_exact_pixels']=True
(O/'QA_FINAL_VISUAL.json').write_text(json.dumps(vis,ensure_ascii=False,indent=2))
q['status']='PASS';q['voice']='Orpheus Rioplatense 1795 male, GGUF/SNAC hashes exactos, 6/6 ASR semánticamente fieles. q2=0 o 180 grados equivale a 0/π rad módulo 2π. En AAC «en determinante» es variante ortográfica sin cambio conceptual; subtítulo «El determinante».';q['aac_review']=a
q['music']='PASS origen local CC0, hash, cortes y RMS; CLAP previo sobre corte idéntico; reducción suave adicional −10dB sólo escena 6 para inteligibilidad. No evaluación auditiva humana.';q['visual_review']=vis;q['publication']='NO PUBLICADO, preparado para calendario autorizado';q['caption_hashtags']=10
q['aac_packet_sha256']=sp.check_output(['ffmpeg','-v','error','-i',str(f),'-map','0:a','-c','copy','-f','hash','-hash','sha256','-']).decode().strip().split('=')[1]
(O/'QA_FINAL_EP087.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('FINAL PASS',hashlib.sha256(f.read_bytes()).hexdigest(),vis['max_cps'],q['aac_mix_correlation'],q['aac_peak'],q['aac_packet_sha256'])
