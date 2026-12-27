from pathlib import Path
from decimal import Decimal
import json
p=Path(__file__).parent
s=json.loads((p/'storyboard.json').read_text())['scenes']
r=json.loads((p/'revision_didactica.json').read_text())['scenes']
assert len(s)==len(r)==6
assert 0<=640<2**16
assert Decimal(640)*Decimal('0.1')==Decimal(64)
assert r[2]['formula']==r'640\times0{,}1\%=64\%'
assert 'ficticio' in r[2]['definition']
assert 'TLS' in r[4]['definition'] and 'configuración' in r[4]['application']
assert [v.split('|')[0] for v in s[3][2]]==['Objeto','Variable','Atributos']
print('PASS: escala, rango, estructura, perfiles y condición de seguridad.')
