"""Generate only requested replacement candidates, keeping approved take files untouched."""
from pathlib import Path
try:
    from src.voz.orpheus import Orpheus  # repository shared voice engine
except ModuleNotFoundError:
    from orpheus import Orpheus  # local restored production workspace
import json,sys,os
root=Path(__file__).parent.parent; out=root/'final/retakes';out.mkdir(parents=True,exist_ok=True); model=root/'runtime/models'; rows=json.loads((root/'guion.json').read_text())
m=Orpheus(model/'model.gguf',model/'snac',hilos=8)
mf=out/'narracion_retakes.json';retakes=json.loads(mf.read_text())if mf.exists()else {}
for i in map(int,sys.argv[1:]):
 row=rows[i-1]
 for seed in tuple(int(i)for i in os.environ.get('SEEDS','1337,2026,777').split(',')):
  p=out/f'voz_{i:02d}_{seed}.wav'
  try:
   r=m.sintetizar(row['spoken'],p,semilla=seed,voz='male');retakes[p.name]=r;(out/'narracion_retakes.json').write_text(json.dumps(retakes,ensure_ascii=False,indent=2)); break
  except Exception as e:print(i,seed,'FAIL',e,flush=True)
