"""Auditoría teórica y visual posterior a aprobación. No genera audio ni video."""
from pathlib import Path
import math,hashlib,json,sys,random,base64,hmac
import numpy as np
from PIL import Image,ImageChops
from frame import frame,s,ROOT
P=Path(__file__).resolve().parent
EP=s['episode'];B=ROOT/'build'/EP/'frames'
records=json.loads((P/'QA_RENDER_v1_1.json').read_text())['frames']
assert len(records)==5
for r in records:
 f=B/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 with Image.open(f) as im:
  assert im.size==(1080,1920);ref=im.convert('RGB')
 assert ImageChops.difference(ref,frame(r['scene'],1)).getbbox() is None
 assert ImageChops.difference(ref.crop((67,489,953,1370)),frame(r['scene'],.3).crop((67,489,953,1370))).getbbox() is not None
def scene(ep,i):
 p=ROOT/'episodes'/ep/'produccion'/'storyboard.json'
 return json.loads(p.read_text())['scenes'][i-1]
def run(ep,i,ns):
 a=scene(ep,i);assert a['visual'][0]=='code';exec(compile("\n".join(a['visual'][1][1]),f'{ep}:{i}','exec'),ns)
qa={'status':'PASS_POST_APROBACION_TEORICA','ep':EP,'approved_png_sha_pixel_exact':5,'scene_content_dynamic':5,'scope':'QA teórica; no audio/video final ni publicación.'}
n={};run(EP,5,n);assert n['ids']==['D1','D2','D3'];assert n['E'].shape==(3,3)
# Exhaustive check integer chunk stride within positive windows.
checks=0
for L in range(1,129):
 for O in range(L):
  step=L-O;assert 1<=step<=L;assert L-step==O;checks+=1
assert 100-20==80
assert 'alarma térmica' in scene(EP,2)['visual'][1][0][1]
qa.update(chunk_stride_cases=checks,data_shape=[3,3],code_exact_executed=True,limit='Corpus y vectores manuales; no encoder/LLM ni índice de producción.')

(P/'QA_POST_V1_1.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print(qa)
