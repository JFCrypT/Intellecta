from pathlib import Path
import hashlib,json,math
import numpy as np
from PIL import Image
from frame import frame,s,ROOT
p=Path(__file__).parent;b=ROOT/'build/EP076/frames'
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
g=json.loads((ROOT/'docs/MANIFIESTO_FOTOGRAMAS_PRIORITARIOS_v1.1.json').read_text())
for r in m['frames']:
 f=b/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']==next(x for x in g['records'] if x['id']=='EP076' and x['scene']==r['scene'])['sha256']
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),np.asarray(frame(r['scene'])))
 assert not np.array_equal(np.asarray(frame(r['scene'],.35))[:1370],np.asarray(frame(r['scene']))[:1370])

from fractions import Fraction
assert s['scenes'][3]['formula']==r'a_t=\pi(s_t),\quad s_{t+1}=U(s_t,a_t,o_t)'
temps=(22,24,26);assert Fraction(sum(temps),len(temps))==24 and max(temps)==26 and max(temps)>25
assert (max((22,24,25))>25) is False
# Independent state accumulation, explicit action and observation; illustrative not actual LLM.
state={"goal":"media|max|alert","observations":(),"results":{},"step":0}
for action,obs in (("read",temps),("mean",24),("max",26),("alert",True)):
 state["step"]+=1
 if action=="read":state["observations"]=obs
 else:state["results"][action]=obs
assert state["observations"]==temps and state["results"]=={"mean":24,"max":26,"alert":True}
print("PASS 6 exact/dynamic, independent state trajectory and threshold boundary; no LLM or physical sensor")
