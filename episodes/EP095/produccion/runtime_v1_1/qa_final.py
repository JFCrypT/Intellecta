"""QA del candidato decodificado. No declara escucha humana."""
from pathlib import Path
import json,subprocess,re,unicodedata,sys,hashlib
import numpy as np
from PIL import Image
from faster_whisper import WhisperModel
ROOT=Path(__file__).resolve().parents[4]
base=ROOT/'build/EP095';out=base/'final';vid=out/'EP095_candidato.mp4'
p=json.loads((out/'plan.json').read_text())
def cmd(a):return subprocess.check_output(a)
def audio(f,sr=24000):
 return np.frombuffer(cmd(['ffmpeg','-v','error','-i',str(f),'-vn','-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4').copy()
def normalize(s):
 s=s.lower();s="".join(c for c in unicodedata.normalize("NFD",s) if not unicodedata.combining(c))
 # number orthography and accepted acronym transcriptions; no omissions or fuzzy matches.
 patterns={
 r"\b(?:rag|r a g|erre a ge)\b":"rag",
 r"\b(?:embedding|embeding|em bedding|en beding)\b":"embedding",
 r"\b(?:recall|re call|ricol)\b":"recall",
 r"\b(?:argon2id|argon 2 id|argon dos i de|argon dos id|argon 2 i d)\b":"argon2id",
 r"\b(?:salt|sal t)\b":"salt",
 r"\b(?:rfc|erre efe ce|r f c)\b":"rfc",
 r"\b(?:cryptography|criptography|criptografi|cripto grafi|crypto grafi)\b":"cryptography",
 r"\b(?:phc|pe hache ce|p h c)\b":"phc",
 r"\b(?:passkey|pass key|pasqui|pas qui|paski)\b":"passkey",
 r"\b(?:python|paiton|payton|piton)\b":"python",
 r"\b(?:r p|erre pe|rp)\b":"rp",
 r"\b(?:sha[- ]?256|sha doscientos cincuenta y seis|ese ache a doscientos cincuenta y seis)\b":"sha256",
 r"\b(?:json|j son|yeison|yason)\b":"json",
 r"\b(?:https|h t t p s|ache te te pe ese)\b":"https",
 r"\b(?:tls|te ele ese|t l s)\b":"tls",
 r"\b(?:hkdf|h k d f|ache ka de efe)\b":"hkdf",
 r"\b(?:hmac|h mac|ache mac|ache eme a ce)\b":"hmac",
 r"\b(?:finished|finishd|finisht)\b":"finished",
 r"\b(?:handshake|hand shake|jandsheik|jand sheik)\b":"handshake",
 r"\b(?:transcript|trans cript)\b":"transcript",
 r"\b(?:benchmark|bench mark)\b":"benchmark",
 r"\b(?:byte|bait)\b":"byte",r"\b(?:bytes|baits)\b":"bytes",
 r"\b9[., ]?106\b":"nueve mil ciento seis",
 r"\b100\b":"cien",r"\b20\b":"veinte",r"\b80\b":"ochenta",
 r"\b3\b":"tres",r"\b2\b":"dos",r"\b1\b":"uno",r"\b0\b":"cero",
 r"\b5\b":"cinco",r"\b10\b":"diez",r"\b35\b":"treinta y cinco",
 r"\b64\b":"sesenta y cuatro",r"\b4\b":"cuatro",r"\b16\b":"dieciseis",
 r"\b32\b":"treinta y dos",r"\b45\b":"cuarenta y cinco",
 r"\b0[,.]949\b":"cero coma nueve cuatro nueve",r"\b0[,.]316\b":"cero coma tres uno seis",r"\b0[,.]5\b":"cero coma cinco"
 }
 for a,b in sorted(patterns.items(),key=lambda kv: 0 if "[,.]" in kv[0] else 1):s=re.sub(a,b,s)
 return " ".join(re.findall(r"[a-z0-9]+",s))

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
approved=json.loads((ROOT/'episodes/EP095/produccion/QA_RENDER_v1_1.json').read_text())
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
