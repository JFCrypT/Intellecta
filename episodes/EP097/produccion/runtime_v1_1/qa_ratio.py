from pathlib import Path
import json,wave,numpy as np
root=Path(__file__).resolve().parents[4];o=root/'build/EP097/final'
def read(p):
 with wave.open(str(p),'rb') as w:
  assert w.getframerate()==24000
  return np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)/32768
p=json.loads((o/'plan.json').read_text())
x=read(o/'narracion.wav');y=read(o/'musica.wav')
rows=[]
for c in p['segments']:
 lo=round(c['voice_start_s']*24000);hi=round(c['voice_end_s']*24000)
 n=x[lo:hi];m=y[lo:hi]
 a=np.abs(n)>.025
 v=20*np.log10(np.sqrt(np.mean(n[a]**2))/np.sqrt(np.mean(m[a]**2)))
 rows.append({'cue':c['cue'],'ratio_dB':float(v)})
assert min(row['ratio_dB'] for row in rows)>19
(o/'QA_RATIO.json').write_text(json.dumps(rows,indent=2)+'\n')
print('min ratio',min(row['ratio_dB'] for row in rows))
