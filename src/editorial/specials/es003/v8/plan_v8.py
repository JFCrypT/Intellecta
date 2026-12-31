"""Concatenate verified natural Spanish takes; storyboard derives from actual speech, not fixed visuals."""
import json,hashlib,subprocess,math,wave,re,unicodedata
from pathlib import Path
from difflib import SequenceMatcher
import numpy as np
p=Path(__file__).resolve().parent;rate=48000;frame_samples=2000
records=json.loads((p/'locuciones.json').read_text())
sel=json.loads((p/'selected.json').read_text());assert len(sel)==len(records)==12
def ff(cmd):return subprocess.check_output(['ffmpeg','-v','error',*cmd])
def write(name,x):
 with wave.open(str(p/name),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(np.rint(np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def normalize(t):
 t=t.lower()
 t=re.sub(r'\b62[,.]9\s*%?',lambda m:'sesenta y dos coma nueve'+(' por ciento' if '%' in m.group() else ''),t)
 t=re.sub(r'\b23[,.]1\s*%?',lambda m:'veintitres coma uno'+(' por ciento' if '%' in m.group() else ''),t)
 t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
 t=re.sub(r'\bsoft\s*max\b','softmax',t);t=re.sub(r'\btoquens\b','tokens',t);t=re.sub(r'\btoquen\b','token',t)
 return re.findall(r'[a-z0-9]+',t)
t=0;parts=[];timings=[];subs=[];frame_marks=[]
for i,(r,s) in enumerate(zip(records,sel),1):
 assert int(r['id'])==i and s['accepted']
 f=p/'raw'/s['file'];j=json.loads(f.with_suffix('.json').read_text());assert hashlib.sha256(f.read_bytes()).hexdigest()==j['sha256']
 assert r['text']==j['expected']
 tx=next(q for q in j['asr'] if q['beam']==s['beam'])
 w=np.frombuffer(ff(['-i',str(f),'-ac','1','-ar',str(rate),'-f','f32le','-']),np.float32).copy()
 # Original natural speed. Existing trimmed margin 80 ms retained; no scene-dependent stretching.
 start=t/rate;gain=min(.125/max(float(np.sqrt(np.mean(w*w))),1e-7),.68/max(abs(w)))
 w*=gain;fade=240;w[:fade]*=np.linspace(0,1,fade);w[-fade:]*=np.linspace(1,0,fade)
 parts.append(w);t+=len(w);end=t/rate
 # Add only natural paragraph separation; default trimmed ends already have ordinary breath margin.
 pause=.10 if i in (2,8) else .02
 if i<12:pad=round(pause*rate);parts.append(np.zeros(pad,np.float32));t+=pad
 timings.append(dict(cue=i,start=start,end=end,next_start=t/rate,text=r['text'],asr=tx['transcript'],seed=j['synthesis'].get('semilla'),gain=float(gain),word_count=len(r['text'].split()),raw_file=f.name,reason=s.get('reason','exact normalized'),tempo=1.0))
 # Map original written words to ASR expanded words (numbers may map to several).
 ex=r['text'].split();en=[];ex_idx=[]
 for a,word in enumerate(ex):
  arr=normalize(word)
  for q in arr:en.append(q);ex_idx.append(a)
 obs=[];ow=[]
 ws=tx['words']
 for a,word in enumerate(ws):
  arr=normalize(word['word'])
  for q in arr:obs.append(q);ow.append(a)
 mat=SequenceMatcher(None,en,obs,autojunk=False);mapped={}
 for a,b,n in mat.get_matching_blocks():
  for h in range(n):mapped.setdefault(ex_idx[a+h],set()).add(ow[b+h])
 # Group exact written text into short readable subtitle clauses.
 chunks=[];cur=[];k=0
 for tok in ex:
  if cur and len(' '.join(cur+[tok]))>44:chunks.append(cur);cur=[]
  cur.append(tok)
  if tok.endswith(('.', '?', '!',';',':')) and len(' '.join(cur))>=23:chunks.append(cur);cur=[]
 if cur:chunks.append(cur)
 phrases={
  1:['Le preguntás a un modelo','«¿Tomamos café?» y responde sí.','Repetís la misma pregunta y aparece no.','¿Cómo pueden salir dos respuestas diferentes','sin cambiar los pesos?'],
  2:['Vamos a seguir un único ejemplo,','con un modelo de juguete','cuyos números elegimos para ver la operación.'],
  3:['El texto entra dividido en tokens;','a cada token le corresponde un vector','que incorpora su posición.'],
  4:['Para predecir qué viene después','del signo de pregunta,','el modelo transforma el vector','de ese último token en una consulta','y la compara con las claves','de los tokens que ya tiene.'],
  5:['Así calcula cuánto pesa cada uno;','la máscara causal evita','consultar posiciones futuras.'],
  6:['Esos pesos se aplican a los vectores de valor','y sus contribuciones se suman:','la representación del último token','ya incorpora información de su contexto.'],
  7:['En este bloque, las conexiones residuales,','la normalización y una red no lineal','la refinan antes de proyectarla','sobre el vocabulario.'],
  8:['El resultado son puntuaciones','que softmax convierte en probabilidades.'],
  10:['Si elegimos siempre el más probable,','sale sí; si muestreamos','esa misma distribución,','también puede salir no.'],
  11:['Después añadimos el token elegido','y repetimos la operación.'],
  12:['No hace falta cambiar los pesos','para que cambie la respuesta:','basta con cambiar la regla de selección','o el resultado del muestreo.']
 }
 if i in phrases:
  assert ' '.join(phrases[i])==r['text'],(i,phrases[i],r['text'])
  chunks=[q.split() for q in phrases[i]]
 if i==9:
  # Explicit numeric caption notation aligns with actual ASR timestamps; no words lost semantically.
  for a1,b1,txt in [(0,1.20,'Y acá está la diferencia:'),(1.96,4.08,'en nuestro ejemplo el token sí tiene un'),(4.08,6.12,'62,9 %'),(6.12,8.15,'y no, un 23,1 %.')]:
   subs.append(dict(start=start+a1,end=min(end,start+b1),text=txt,cue=i))
  continue
 for c in chunks:
  idxs=range(k,k+len(c));actual=sorted(set(j for h in idxs for j in mapped.get(h,())))
  if len(actual)>=1:
   left=start+ws[actual[0]]['start'];right=start+ws[actual[-1]]['end']+.055
  else:
   voice0=ws[0]['start'];voice1=ws[-1]['end'];left=start+voice0+(voice1-voice0)*k/len(ex);right=start+voice0+(voice1-voice0)*(k+len(c))/len(ex)
  left=max(start,left,.0833333);right=min(end,max(left+.35,right))
  if subs and left<subs[-1]['end']:subs[-1]['end']=left
  subs.append(dict(start=left,end=right,text=' '.join(c),cue=i));k+=len(c)
narr=np.concatenate(parts)
# round up to frame boundary, keeping a natural final breath before playback termination.
total=math.ceil((len(narr)+round(.16*rate))/frame_samples)*frame_samples
narr=np.pad(narr,(0,total-len(narr)));write('narracion_unmixed.wav',narr)
# Scene starts derive from voice phrases. No stretching or clipping speech.
groups=[('ES003v8Apertura',1,2),('S01Embed',3,3),('S02Query',4,4),('S03Mask',5,5),('S04Values',6,6),('S05Block',7,7),('S06Logits',8,9),('S07Choose',10,10),('S08Repeat',11,12)]
starts=[0]+[round(timings[lo-1]['start']*24) for _,lo,_ in groups[1:]]
ends=starts[1:]+[total//frame_samples]
plan=[dict(scene=g[0],f0=a,f1=b,frames=b-a,duration=(b-a)/24,cues=list(range(g[1],g[2]+1))) for g,a,b in zip(groups,starts,ends)]
assert sum(q['frames'] for q in plan)==total//frame_samples
(p/'qa/timing_narrativa.json').write_text(json.dumps(dict(duration=total/rate,frames=total//frame_samples,samples=total,cues=timings,scene_plan=plan,pace_wpm=238/(total/rate)*60),indent=2,ensure_ascii=False))
(p.parent/'source/timeline.json').write_text(json.dumps({q['scene']:q['duration'] for q in plan},indent=2))
(p/'qa/subtitles.json').write_text(json.dumps(subs,ensure_ascii=False,indent=2))
def stamp(t,ass=True):
 unit=100 if ass else 1000;k=round(t*unit);hh,k=divmod(k,3600*unit);mm,k=divmod(k,60*unit);ss,f=divmod(k,unit)
 return f'{hh}:{mm:02d}:{ss:02d}.{f:02d}' if ass else f'{hh:02d}:{mm:02d}:{ss:02d},{f:03d}'
header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Intellecta,DejaVu Sans,40,&H00E9F2F5,&H00E9F2F5,&H00291C07,&H00291C07,-1,0,0,0,100,100,0,0,1,3,0,2,70,70,62,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
(p/'subtitulos.ass').write_text(header+''.join(f"Dialogue: 0,{stamp(s['start'])},{stamp(s['end'])},Intellecta,,0,0,0,,{s['text']}\n" for s in subs))
(p/'subtitulos.srt').write_text('\n'.join(f"{i}\n{stamp(s['start'],False)} --> {stamp(s['end'],False)}\n{s['text']}\n" for i,s in enumerate(subs,1)))
print(json.dumps(dict(total=total/rate,frames=total//frame_samples,scene_plan=plan,pace_wpm=238/(total/rate)*60),indent=2))
