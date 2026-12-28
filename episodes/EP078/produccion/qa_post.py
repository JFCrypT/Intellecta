from pathlib import Path
import hashlib,json,math
import numpy as np
from PIL import Image
from frame import frame,s,ROOT
p=Path(__file__).parent;b=ROOT/'build/EP078/frames'
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
g=json.loads((ROOT/'docs/MANIFIESTO_FOTOGRAMAS_PRIORITARIOS_v1.1.json').read_text())
for r in m['frames']:
 f=b/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']==next(x for x in g['records'] if x['id']=='EP078' and x['scene']==r['scene'])['sha256']
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),np.asarray(frame(r['scene'])))
 assert not np.array_equal(np.asarray(frame(r['scene'],.35))[:1370],np.asarray(frame(r['scene']))[:1370])

ns={};exec("\n".join(s["scenes"][3]["visual"][1]),ns);V=ns["verificar"]
xs=[22,24,26]
assert V(xs,(24,26,True)) and V((22,24,25),(71/3,25,False))
for sample in (None,[],[22,None,26],[22,True,26],[22,float("nan"),26],[22,float("inf"),26],"22,24,26"):
 assert V(sample,(24,26,True)) is False
for rep in (None,(),[24,26,True],(24,26),(24,26,1),(24,None,True),(float("nan"),26,True),(25,26,True),(24,27,True),(24,26,False)):
 assert V(xs,rep) is False
exec("\n".join(s["scenes"][4]["visual"][1]),ns)
# independently calculate using exact ratio; no benchmark model
from fractions import Fraction
assert Fraction(sum(xs),len(xs))==24
assert [V(xs,p) for p in [(25,26,True),(24,26,True)]]==[False,True]
assert next((p for p in [(25,26,True),(24,25,True),(24,26,True)][:2] if V(xs,p)),None) is None
assert (1/2)==.5 and s["scenes"][5]["formula"]==r'r=N_{\mathrm{aceptadas}}/N_{\mathrm{evaluadas}}'
print("PASS 6 exact/dynamic; visible Python code; 7 malformed samples + 10 malformed/rejected reports, threshold edge; at most 2 attempts; no LLM benchmark")
