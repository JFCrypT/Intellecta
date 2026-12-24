import json,re,unicodedata,hashlib,shutil
from pathlib import Path
root=Path(__file__).parent;out=root/'voice-cues';cues=json.loads((root/'cues_selected.json').read_text())
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
 for w,n in [('veintitres',23),('diecinueve',19),('quince',15),('ocho',8),('seis',6),('cinco',5),('dos',2)]:s=re.sub(r'\b'+w+r'\b',str(n),s)
 s=re.sub(r'\ba[ ,]+e[ ,]+(?:ese|s)\b','aes',s)
 return re.findall(r'\w+',s)
rows=[];actions=[]
for i,c in enumerate(cues,1):
 base=out/f'voz_{i:02}.wav';m=base.with_suffix('.json')
 candidates=[(base,m,[out/f'asr_{i:02}.json',out/f'asr_medium_{i:02}.json'],'original')]
 for p in sorted((out/'retakes').glob(f'cue_{i:02}_seed*')):
  b=p/base.name;mm=p/m.name
  if b.is_file() and mm.is_file():candidates.append((b,mm,[p/'asr_small.json',p/'asr_medium.json'],p.name))
 found=[]
 for b,mm,qs,name in candidates:
  z=json.loads(mm.read_text());sha=hashlib.sha256(b.read_bytes()).hexdigest();assert z['sha256']==sha
  for q in qs:
   if not q.exists():continue
   d=json.loads(q.read_text())
   if d['sha256']!=sha:continue
   if norm(z['texto'])==norm(d['transcription']):found.append((b,mm,z,d,name,q.name));break
 if not found:
  print('UNRESOLVED',i,[(name, [json.loads(q.read_text())['transcription'] for q in qs if q.exists()]) for b,mm,qs,name in candidates]);continue
 b,mm,z,d,name,asr=found[-1]
 rows.append({'cue':i,'source':name,'sha256':z['sha256'],'expected':z['texto'],'transcribed':d['transcription'],'method':asr})
 if b!=base:actions.append((i,b,mm,base,m,z,c))
(root/'QA_VOZ_SELECCION.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
if len(rows)==len(cues):
 for i,b,mm,base,m,z,c in actions:
  original=out/'originals'/f'cue_{i:02}';original.mkdir(parents=True,exist_ok=True)
  if not (original/base.name).exists():
   shutil.copy2(base,original/base.name);shutil.copy2(m,original/m.name)
  shutil.copy2(b,base);shutil.copy2(mm,m);c['text']=z['texto'].replace('A, E, ese','AES')
 (root/'cues_selected.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2))
 print('PASS',len(rows))
else:print('PARTIAL',len(rows))
