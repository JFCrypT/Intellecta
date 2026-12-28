"""Ejecutar desde el directorio privado de recuperación con el MP4 original, derivado y reserva descomprimida en ep070/. No versionar medios."""
import json, subprocess as sp, hashlib, pathlib, re
import numpy as np
from PIL import Image
from scipy.signal import correlate
from io import BytesIO
root=pathlib.Path('.')
p=json.loads((root/'ep070/episodes/EP070/produccion/qa_final_v1_1/plan.json').read_text())
src=root/'EP070_FINAL_v1.1.mp4'; dst=root/'EP070_FINAL_v1.1_89.5s.mp4'
ratio=2685/2740
def cmd(*args): return sp.check_output(args)
def img(f,t):
    return Image.open(BytesIO(cmd('ffmpeg','-v','error','-ss',str(t),'-i',str(f),'-frames:v','1','-f','image2pipe','-vcodec','png','-'))).convert('RGB')
def pcm(f,filters=None):
    a=['ffmpeg','-v','error','-i',str(f),'-vn']
    if filters:a+=['-af',filters]
    a+=['-ar','24000','-ac','1','-f','f32le','-']
    return np.frombuffer(cmd(*a),dtype='<f4')
ref=pcm(root/'ep070/build/EP070/final/mezcla.wav','atempo=1.02048417132216,apad,atrim=duration=89.5')
out=pcm(dst); assert len(ref)==2148000
audio=[]
for seg in p['segments']:
    a,b=[int(seg[k]*ratio*24000) for k in ('voice_start_s','voice_end_s')]
    aa=ref[a:b]; bb=out[a:b]; r=float(np.corrcoef(aa,bb)[0,1]); assert r>.99,(seg['cue'],r)
    audio.append({'cue':seg['cue'],'start':a/24000,'end':b/24000,'correlation':r})
visual=[]
sheet=Image.new('RGB',(6*180,4*320))
for i,c in enumerate(p['captions']):
    mid=(c['first_frame']+c['last_frame_exclusive'])/60
    x=img(src,mid); y=img(dst,mid*ratio)
    mae=float(np.mean(np.abs(np.asarray(x,dtype=np.int16)-np.asarray(y,dtype=np.int16))))
    assert mae<2,(i,mae)
    visual.append({'caption':i+1,'cue':c['cue'],'lines':c['lines'],'mean_absolute_rgb_error':mae,'cps':len(' '.join(c['lines']))/((c['last_frame_exclusive']-c['first_frame'])/30*ratio)})
    sheet.paste(y.resize((180,320)),((i%6)*180,(i//6)*320))
sheet.save('EP070_ajuste_montaje.jpg',quality=95)
assert max(v['cps'] for v in visual)<22
sp.run(['ffmpeg','-v','error','-i',str(dst),'-f','null','-'],check=True)
r={'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'output_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'duration_s':89.5,'tempo':1/ratio,'audio_cues':audio,'visual_captions':visual,'method':'time stretch of original reference PCM with pitch-preserving atempo, output verified per cue against transformed source; original source ASR validated 19/19. No independent new ASR claimed.'}
pathlib.Path('EP070_ajuste_QA.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
print('Cues',len(audio),'min correlation',min(x['correlation'] for x in audio),'captions',len(visual),'max MAE',max(x['mean_absolute_rgb_error'] for x in visual),'max CPS',max(x['cps'] for x in visual),'peak',float(np.max(np.abs(out))))
