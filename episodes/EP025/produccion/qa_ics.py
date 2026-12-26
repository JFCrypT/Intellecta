"""Comprobación independiente de la coherencia conceptual del ejemplo, no prueba de planta."""
from pathlib import Path
import json
D=Path(__file__).parent
s=json.loads((D/'storyboard.json').read_text())
r=json.loads((D/'revision_didactica.json').read_text())
assert len(s['scenes'])==len(r['scenes'])==6
assert r['scenes'][1]['formula']=='e(t)=r(t)-y(t)'
pairs=[(0,0),(0,1),(1,0),(.6,.5),(.5,.6),(.5,.5)]
for ref,y in pairs:
 e=ref-y
 assert (e>0)==(ref>y) and (e<0)==(ref<y) and (e==0)==(ref==y)
assert s['scenes'][1][-1]=='loop'
assert [v.split('|')[0] for v in s['scenes'][1][2]]==['Sensor','PLC','Válvula','Tanque']
assert s['scenes'][-1][-1]=='purdue'
assert 'DMZ industrial entre niveles 3 y 4' in r['scenes'][-1]['application']
assert 'No sustituye zonas y conductos' in r['scenes'][-1]['application']
print('PASS: 6 signos de error negativos/positivos/cero, 6 escenas, circuito conceptual, Purdue/DMZ.')
