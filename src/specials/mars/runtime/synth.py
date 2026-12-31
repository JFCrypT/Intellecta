import os,json,sys,re
from pathlib import Path
try:
    from src.voz.orpheus import Orpheus  # repository shared voice engine
except ModuleNotFoundError:
    from orpheus import Orpheus  # local restored production workspace
root=Path(__file__).parent.parent; model=root/'runtime/models'
out=root/'final/voice';out.mkdir(parents=True,exist_ok=True)
rows=json.loads((root/'guion.json').read_text());meta=out/'narracion.json'
res=json.loads(meta.read_text()) if meta.exists() else {}
motor=Orpheus(model/'model.gguf',model/'snac',hilos=8)
for i,row in enumerate(rows,1):
 k=str(i);dst=out/f'voz_{i:02d}.wav'
 if dst.is_file() and k in res and int(os.environ.get('FORCE','0'))!=i:continue
 if len(sys.argv)>1 and i not in [int(x)for x in sys.argv[1:]]:continue
 for seed in (42,1337,2026,777):
  try:
   r=motor.sintetizar(row['spoken'],dst,semilla=seed,voz='male')
   res[k]=r;meta.write_text(json.dumps(res,ensure_ascii=False,indent=2));break
  except Exception as e:
   print('FAIL',i,seed,str(e),flush=True)
 else:raise RuntimeError(f'No se sintetizó {i}')
