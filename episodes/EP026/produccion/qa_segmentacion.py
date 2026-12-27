"""Comprobación de la coherencia del modelo conceptual, no una configuración de planta."""
from pathlib import Path
import json
p=Path(__file__).parent
s=json.loads((p/'storyboard.json').read_text())['scenes']
r=json.loads((p/'revision_didactica.json').read_text())['scenes']
assert len(s)==len(r)==6
assert [v.split('|')[0] for v in s[1][2]]==['Zona IT','Zona intermedia','Zona OT']
assert [v.split('|')[0] for v in s[2][2]]==['Zona A','Conducto','Zona B']
assert [v.split('|')[0] for v in s[3][2]]==['Gestión','Intermedio','Operación']
assert 'requisitos comunes de seguridad' in r[1]['definition'] and 'requisitos comunes de seguridad' in r[2]['definition']
assert 'medidas complementarias' in r[4]['definition']
assert 'riesgo' in r[5]['definition']
print('PASS: 6 escenas, zonas, conducto, mediación, controles complementarios y riesgo.')
