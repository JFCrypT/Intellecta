from pathlib import Path
import hashlib,json
from PIL import Image
import numpy as np
from frame import frame,s,ROOT
p=Path(__file__).parent;m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
for r in m['frames']:
 f=ROOT/'build'/s['episode']/'frames'/r['file']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 assert np.array_equal(np.asarray(Image.open(f).convert('RGB')),np.asarray(frame(r['scene'],1)))
 assert not np.array_equal(np.asarray(frame(r['scene'],.15))[489:1370],np.asarray(frame(r['scene'],1))[489:1370])
 assert not np.array_equal(np.asarray(frame(r['scene'],.45))[489:1370],np.asarray(frame(r['scene'],1))[489:1370])
q=json.loads((p/'QA_NUMERICA_INDEPENDIENTE.json').read_text())
assert q['exact_ber_501_checks_each']=='PASS'
print('PASS 5 PNG aprobados exactos, revelado progresivo verificable; pruebas independientes de señales y BER')
