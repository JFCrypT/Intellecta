from pathlib import Path
import sys,json,hashlib,io,subprocess,os
import numpy as np
from PIL import Image
root=Path(__file__).parent;out=root/'final_candidate';src=Path(os.environ.get('INTELLECTA_EP008_SOURCE',str(root.parent/'ep008-repo/episodes/EP008/produccion')));sys.path.insert(0,str(src));import render
p=json.loads((out/'plan.json').read_text());assert 45<=p['duration_s']<=120
video=out/'EP008_CANDIDATO_FINAL.mp4';rows=[]
for i in range(1,8):
 seg=[s for s in p['segments'] if s['scene']==i];a=seg[0]['first_frame'];b=seg[-1]['last_frame_exclusive'];source=Image.open(src.parent/'frames'/f'EP008_{i:02}.png').convert('RGB');last=Image.open(out/f'frame_{i:02}_{b-1:04}.png').convert('RGB');first=Image.open(out/f'frame_{i:02}_{a:04}.png').convert('RGB');x=np.asarray(source)[:1508];y=np.asarray(last)[:1508];z=np.asarray(first)[:1508];assert np.array_equal(x,np.asarray(render.frame(i,.85))[:1508]);assert np.array_equal(y,np.asarray(render.frame(i,1))[:1508]);motion=int(np.count_nonzero(np.any(y!=z,axis=2)));assert motion>0
 rows.append({'scene':i,'source_sha256':hashlib.sha256((src.parent/'frames'/f'EP008_{i:02}.png').read_bytes()).hexdigest(),'approved_preview_reproduced_exactly':True,'last_animated_frame_exact':True,'motion_pixels':motion})
widths=[render.f(40).getlength(t) for r in p['segments'] for t in r['lines']];cps=[len(r['text'])/((r['last_frame_exclusive']-r['first_frame'])/30) for r in p['segments']];assert max(widths)<=830 and max(cps)<=18.9+.00001
j={'frames':rows,'duration_s':p['duration_s'],'max_cps':max(cps),'max_line_width_px':max(widths),'max_chars':max(len(t) for r in p['segments'] for t in r['lines']),'subtitles':len(p['segments'])}
(out/'QA_INTEGRIDAD_VISUAL_ANIMACION.json').write_text(json.dumps(j,indent=2));print(j)
