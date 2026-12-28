from pathlib import Path
import hashlib,json,math
import numpy as np
from PIL import Image
from frame import frame,s,ROOT
p=Path(__file__).parent;b=ROOT/'build/EP077/frames'
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
g=json.loads((ROOT/'docs/MANIFIESTO_FOTOGRAMAS_PRIORITARIOS_v1.1.json').read_text())
for r in m['frames']:
 f=b/r['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']==next(x for x in g['records'] if x['id']=='EP077' and x['scene']==r['scene'])['sha256']
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),np.asarray(frame(r['scene'])))
 assert not np.array_equal(np.asarray(frame(r['scene'],.35))[:1370],np.asarray(frame(r['scene']))[:1370])

from jsonschema import Draft202012Validator
schema={"type":"object","properties":{"sensor_id":{"type":"string","enum":["S1"]}},"required":["sensor_id"],"additionalProperties":False}
v=Draft202012Validator(schema);payload=json.loads("\n".join(s["scenes"][1]["visual"][1]))
assert payload["name"]=="leer_sensor" and v.is_valid(payload["arguments"])
for invalid in ({},{"sensor_id":"S2"},{"sensor_id":None},{"sensor_id":1},{"sensor_id":"S1","extra":True}):assert not v.is_valid(invalid)
(p/"EP077_contrato_schema.json").write_text(json.dumps(schema,ensure_ascii=False,indent=2)+"\n")
ns={};exec("\n".join(s["scenes"][2]["visual"][1]),ns);exec("\n".join(s["scenes"][3]["visual"][1]),ns)
assert ns["leer_sensor"]("S1")==[22,24,26] and ns["media"]([22,24,26])==24
for fn,arg in [(ns["leer_sensor"],"S2"),(ns["leer_sensor"],None),(ns["leer_sensor"],123),(ns["media"],[])]:
 try:fn(arg);raise AssertionError("accepted incorrect input")
 except ValueError:pass
print("PASS 6 exact/dynamic; schema and payload valid; five invalid schema args and four invalid function inputs rejected; code executed; no device/LLM")
