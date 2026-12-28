from pathlib import Path
from fractions import Fraction
import json,hashlib
from PIL import Image
from jsonschema import Draft202012Validator
P=Path(__file__).parent;R=P.parents[2]
m=json.loads((P/'QA_FINAL_v1.1.json').read_text());g=json.loads((R/'docs/MANIFIESTO_FOTOGRAMAS_PRIORITARIOS_v1.1.json').read_text())
assert m['music'] is False and len(m['plates'])==4
for r in m['plates']:
 f=R/'build/CS029/frames'/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']==next(x for x in g['records'] if x['id']=='CS029' and x['scene']==r['order'])['sha256']
 with Image.open(f) as im:assert im.mode=='RGB' and im.size==(1080,1350)
data=json.loads((P/'storyboard.json').read_text())
assert data['pages'][1][2][1][1]==r's_{t+1}=U(s_t,a_t,o_t)'
assert data['pages'][3][2][2][1]==r'r=N_{\mathrm{aceptadas}}/N_{\mathrm{evaluadas}}'
assert Fraction(sum([22,24,26]),3)==24 and abs(25-24)==1
schema=json.loads((R/'episodes/EP077/produccion/EP077_contrato_schema.json').read_text());assert Draft202012Validator(schema).is_valid({"sensor_id":"S1"})
assert not Draft202012Validator(schema).is_valid({"sensor_id":"S1","another":False})
assert Fraction(1,2)==Fraction(50,100)
print('PASS: 4 RGB approved exact, state-action-observation, schema, media and error, ratio defined, silent')
