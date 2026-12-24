import sys,json,hashlib,subprocess,os
from pathlib import Path
from PIL import Image,ImageChops
import numpy as np
root=Path(__file__).resolve().parent
src=root.parent/'aes-final-approval/episodes/EP038/produccion'
sys.path.insert(0,str(src));import render
out=root/'final_candidate';plan=json.loads((out/'plan.json').read_text());rows=[];refs=Path('/tmp/ep038-v12')
# Recreate approved PNG hashes and compare pre-encode visible core.
for i in range(1,11):
 ref=sorted(refs.glob(f'*_{i:02}.png'))[0]
 digest=hashlib.sha256(ref.read_bytes()).hexdigest();assert digest in (src/'FOTOGRAMAS_SHA256.txt').read_text()
 a=np.array(Image.open(ref).convert('RGB'))
 f=np.array(render.frame(i,1));assert np.array_equal(a,f)
 snapshots=sorted(out.glob(f'frame_{i:02}_*.png'))
 assert len(snapshots)==3
 last=np.array(Image.open(snapshots[-1]).convert('RGB'))
 assert np.array_equal(a[:1508],last[:1508]),i
 motion=np.mean(np.abs(np.asarray(Image.open(snapshots[0]),dtype=float)[:1508]-np.asarray(Image.open(snapshots[1]),dtype=float)[:1508]))
 assert motion>0
 j=int(snapshots[-1].stem.split('_')[-1]);bit=subprocess.check_output(['ffmpeg','-v','error','-ss',f'{j/30:.9f}','-i',str(out/'EP038_CANDIDATO_FINAL.mp4'),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
 decoded=np.frombuffer(bit,np.uint8).reshape((1920,1080,3));mae=float(np.mean(np.abs(decoded[:1508].astype(float)-a[:1508].astype(float))))
 assert mae<6,(i,mae)
 rows.append({'scene':i,'sha256':digest,'source_core_exact':True,'motion_MAE':float(motion),'decoded_core_MAE':mae})
(out/'QA_VISUAL_FINAL.json').write_text(json.dumps(rows,indent=2))
print('10/10 visual core SHA and decoded checks',rows)
