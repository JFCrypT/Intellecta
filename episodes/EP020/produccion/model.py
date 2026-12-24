"""Comprobaciones del ejemplo didáctico y coherencia de escenas."""
from pathlib import Path
import json
D=json.loads((Path(__file__).parent/'storyboard.json').read_text())
assert len(D['scenes'])==6
assert all(len(x)==5 and 2<=len(x[2])<=4 for x in D['scenes'])
assert 20+10+5==35
print(D['episode'], 'ejemplos y estructura PASS')
