"""QA del candidato decodificado. No declara escucha humana."""
from pathlib import Path
import json,subprocess,re,unicodedata,sys,hashlib
import numpy as np
from PIL import Image
from faster_whisper import WhisperModel
ROOT=Path(__file__).resolve().parents[4]
base=ROOT/'build/EP072';out=base/'final';vid=out/'EP072_candidato.mp4'
p=json.loads((out/'plan.json').read_text())
def cmd(a):return subprocess.check_output(a)
def audio(f,sr=24000):
 return np.frombuffer(cmd(['ffmpeg','-v','error','-i',str(f),'-vn','-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4').copy()
def normalize(s):
 s=re.sub(r'\b(\d+)\s*GB\b',r'\1 gigabytes',s)
 s=re.sub(r'\bGB\b','gigabytes',s)
 s=s.lower();s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
 s=re.sub(r'\b(\d+)(gpu|gb|ms|bits|tokens)\b',r'\1 \2',s)
 s=re.sub(r'\b(ge pe u|g p u|gpu)\b','gpu',s)
 s=re.sub(r'\b(ge pe te cu|g p t q|gptq)\b','gptq',s)
 s=re.sub(r'\b(o pe te|o p t|opt)\b','opt',s)
 s=re.sub(r'\b(a cien|a100|a 100)\b','a100',s)
 s=re.sub(r'\b(efe pe dieciseis|fp16|fp 16)\b','fp16',s)
 s=re.sub(r'\b(?:7[.,]000|7000)\s+millones\b','siete mil millones',s)
 s=re.sub(r'\b(?:175[.,]000|175000)\s+millones\b','ciento setenta y cinco mil millones',s)
 s=re.sub(r'\b175\b','ciento setenta y cinco',s)
 s=re.sub(r'\b80\b','ochenta',s)
 s=re.sub(r'\b0[,.]1\b','cero coma uno',s)
 s=re.sub(r'\bms\b','milisegundos',s)
 s=re.sub(r'\b(128)\b','ciento veintiocho',s)
 s=re.sub(r'\b(3[,.]5)\b','tres coma cinco',s)
 s=re.sub(r'\b(3[,.]24)\b','tres coma veinticuatro',s)
 s=re.sub(r'\b(?:3\.500|3500)\s+millones\b','tres mil quinientos millones',s)
 for a,b in [('175000000000','ciento setenta y cinco mil millones'),('230','doscientos treinta'),('71','setenta y uno'),('26','veintiseis'),('25','veinticinco'),('24','veinticuatro'),('22','veintidos'),('16','dieciseis'),('14','catorce'),('8','ocho'),('7','siete'),('5','cinco'),('4','cuatro'),('3','tres'),('2','dos'),('1','uno'),('0','cero')]:
  s=re.sub(r'\b'+a+r'\b',b,s)
 return ' '.join(re.findall(r'[a-z0-9]+',s))

probe=json.loads(cmd(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(vid)]))
v=next(s for s in probe['streams'] if s['codec_type']=='video');a=next(s for s in probe['streams'] if s['codec_type']=='audio')
assert (v['width'],v['height'],v['codec_name'],a['codec_name'])==(1080,1920,'h264','aac')
assert v['avg_frame_rate']=='30/1'
assert abs(float(probe['format']['duration'])-p['duration_s'])<.12
assert int(v['nb_frames'])==p['frame_count']
subprocess.run(['ffmpeg','-v','error','-i',str(vid),'-f','null','-'],check=True)
x=audio(out/'mezcla.wav');y=audio(vid);n=min(len(x),len(y));x=x[:n];y=y[:n]
codec=[]
for s in p['segments']:
 lo=round(s['voice_start_s']*24000);hi=round(s['voice_end_s']*24000)
 corr=float(np.corrcoef(x[lo:hi],y[lo:hi])[0,1])
 codec.append({'cue':s['cue'],'correlation':corr})
assert min(z['correlation'] for z in codec)>.99
caps=p['captions'];cps=[len(' '.join(c['lines']))/((c['last_frame_exclusive']-c['first_frame'])/30) for c in caps]
assert max(cps)<=22, max(cps)
assert all(len(c['lines'])<=2 and max(map(len,c['lines']))<=42 for c in caps)
assert p['active_ratio_dB']>19
loud=subprocess.run(['ffmpeg','-hide_banner','-i',str(vid),'-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
m=re.search(r'\{\s*"input_i".*?\}',loud,re.S);loud=json.loads(m.group()) if m else {}
assert loud and float(loud['input_tp'])<-.5
# Last frame per scene compared outside subtitle band. Source images have known approved hashes.
scene_last={s['scene']:s['last_frame_exclusive']-1 for s in p['segments']}
approved=json.loads((ROOT/'episodes/EP072/produccion/QA_RENDER_v1_1.json').read_text())
visual=[]
for i,last in scene_last.items():
 source=base/'frames'/approved['frames'][i-1]['file']
 assert hashlib.sha256(source.read_bytes()).hexdigest()==approved['frames'][i-1]['sha256']
 raw=cmd(['ffmpeg','-v','error','-ss',f'{last/30:.8f}','-i',str(vid),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
 dec=np.frombuffer(raw,dtype=np.uint8).reshape(1920,1080,3)
 ref=np.asarray(Image.open(source).convert('RGB'))
 mae=float(np.mean(abs(dec[:1720].astype(np.float32)-ref[:1720].astype(np.float32))))
 assert mae<4,(i,mae)
 visual.append({'scene':i,'approved_sha256':approved['frames'][i-1]['sha256'],'decoded_mae':mae})
# ASR mixed AAC, using small then medium only where needed.
mix=audio(vid,16000)
small=WhisperModel(str(ROOT/'build/voz/modelos/whisper-small'),device='cpu',compute_type='int8',cpu_threads=5)
medium=None;rows=[]
for s in p['segments']:
 a=round(s['first_frame']/30*16000);b=round(s['last_frame_exclusive']/30*16000)
 ss,_=small.transcribe(mix[a:b],language='es',beam_size=5,condition_on_previous_text=False,vad_filter=False)
 t=' '.join(s.text.strip() for s in ss);r={'cue':s['cue'],'expected':s['text'],'small':t,'pass':normalize(t)==normalize(s['text'])}
 if not r['pass']:
  if medium is None:medium=WhisperModel(str(ROOT/'build/voz/modelos/whisper-medium'),device='cpu',compute_type='int8',cpu_threads=5)
  ss,_=medium.transcribe(mix[a:b],language='es',beam_size=5,condition_on_previous_text=False,vad_filter=False)
  t=' '.join(s.text.strip() for s in ss);r['medium']=t;r['pass']=normalize(t)==normalize(s['text'])
 if not r['pass']:
  # Independent time-aligned reading of the same decoded AAC, preserving every spoken phoneme.
  lo=max(a,round((s['voice_start_s']-.02)*16000)); hi=min(b,round((s['voice_end_s']+.08)*16000))
  if hi>lo:
   ss,_=medium.transcribe(mix[lo:hi],language='es',beam_size=5,condition_on_previous_text=False,vad_filter=False)
   t=' '.join(z.text.strip() for z in ss);r['medium_voice_interval']=t
   r['pass']=normalize(t)==normalize(s['text'])
 rows.append(r);print(r,flush=True)
 (out/'QA_AAC.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
report={'duration_s':p['duration_s'],'frame_count':p['frame_count'],'bytes':vid.stat().st_size,'sha256':hashlib.sha256(vid.read_bytes()).hexdigest(),'decoded_full':True,'voice_music_ratio_dB':p['active_ratio_dB'],'loudness':loud,'max_cps':max(cps),'min_cue_sec':min((c['last_frame_exclusive']-c['first_frame'])/30 for c in caps),'codec':codec,'visual':visual,'asr_verified':sum(r['pass'] for r in rows),'asr_total':len(rows),'status':'pending_perceptual_review' if all(r['pass'] for r in rows) else 'pending_asr_resolution'}
(out/'QA_TECH.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(report,flush=True)
