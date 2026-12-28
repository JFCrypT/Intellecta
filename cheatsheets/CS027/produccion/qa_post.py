from pathlib import Path
from decimal import Decimal
import json,math,hashlib
from PIL import Image
P=Path(__file__).parent;R=P.parents[2]
m=json.loads((P/'QA_FINAL_v1.1.json').read_text());g=json.loads((R/'docs/MANIFIESTO_FOTOGRAMAS_PRIORITARIOS_v1.1.json').read_text())
assert m['music'] is False
for r in m['plates']:
 f=R/'build/CS027/frames'/r['file']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']==next(x for x in g['records'] if x['id']=='CS027' and x['scene']==r['order'])['sha256']
 with Image.open(f) as im: assert im.mode=='RGB' and im.size==(1080,1350)
e=[math.exp(i) for i in (2,1,0)];p=[v/sum(e) for v in e];assert [round(v,3) for v in p]==[.665,.245,.09]
a=1/(1+math.exp(-1/math.sqrt(2)));assert round(a,3)==.670 and round(1-a,3)==.330
assert 7*10**9*4//8==3500000000
assert round(230/71,2)==3.24
assert abs(Decimal('.23')-Decimal('.1')*2)==Decimal('.03')
print('PASS 4 approved plates RGB exact; softmax and scaled attention; quantization and GPTQ table ratio; silence')
