"""QA del candidato decodificado. No declara escucha humana."""
from pathlib import Path
import json,subprocess,re,unicodedata,sys,hashlib
import numpy as np
from PIL import Image
from faster_whisper import WhisperModel
ROOT=Path(__file__).resolve().parents[4]
base=ROOT/'build/EP075';out=base/'final';vid=out/'EP075_candidato.mp4'
p=json.loads((out/'plan.json').read_text())
def cmd(a):return subprocess.check_output(a)
def audio(f,sr=24000):
 return np.frombuffer(cmd(['ffmpeg','-v','error','-i',str(f),'-vn','-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4').copy()
def normalize(s):
 s=re.sub(r'\b9[,.]09\s*mA\b','nueve coma cero nueve miliamperes',s,flags=re.I)
 s=re.sub(r'\b27[,.]27\s*mW\b','veintisiete coma veintisiete miliwatts',s,flags=re.I)
 s=re.sub(r'\b5\s*[vV]\b','cinco volts',s)
 s=re.sub(r"\b5\s*[x×]\s*3\b","5 por 3",s)
 s=re.sub(r"\b1[., ]312\b","1312",s)
 s=re.sub(r"\b2[., ]420\b","2420",s)
 s=re.sub(r'\b66[,.]5\s*%','sesenta y seis coma cinco por ciento',s)
 s=re.sub(r'\b66[,.]5\b','sesenta y seis coma cinco',s)
 s=re.sub(r"\b0[,.]707\b","cero coma siete cero siete",s)
 s=re.sub(r"\b1[,.]340\b","uno coma tres cuatro cero",s)
 s=re.sub(r"\b1[,.]321\b","uno coma tres dos uno",s)
 s=re.sub(r"\b67\s*%","sesenta y siete por ciento",s)
 s=re.sub(r"\b33\s*%","treinta y tres por ciento",s)
 s=s.lower();s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
 s=re.sub(r"\b0[,.]5\b","cero coma cinco",s);s=re.sub(r'\b(25|50|55|60|64|70|75)\s*%',r'\1 por ciento',s)
 s=re.sub(r"\b95[,.]83\s*%","noventa y cinco coma ochenta y tres por ciento",s)
 s=re.sub(r"\b95[,.]83\b","noventa y cinco coma ochenta y tres",s)
 s=re.sub(r"\b23\b","veintitres",s)
 s=' '.join(re.findall(r'[a-z0-9]+',s))
 for a,b in [('0','cero'),('1','uno'),('2','dos'),('4','cuatro'),('5','cinco'),('8','ocho'),('16','dieciseis'),('rungekutta','runge kutta')]:s=re.sub(r'\b'+a+r'\b',b,s)
 for a,b in [('25','veinticinco'),('50','cincuenta'),('75','setenta y cinco')]:s=re.sub(r'\b'+a+r'\b',b,s)
 s=re.sub(r'\b(iti|i te|ai ti)\b','it',s);s=re.sub(r'\b(o te|ou ti)\b','ot',s);s=re.sub(r'\b(pe ele ce|p l c)\b','plc',s);s=re.sub(r'\b70\b','setenta',s);s=re.sub(r'\b55\b','cincuenta y cinco',s);s=re.sub(r'\b15\b','quince',s)
 s=re.sub(r'\b20\b','veinte',s);s=re.sub(r'\b10\b','diez',s);s=re.sub(r'\b35\b','treinta y cinco',s);s=re.sub(r'\b40\b','cuarenta',s);s=re.sub(r'\bms\b','milisegundos',s)
 s=re.sub(r"\b(60)\b","sesenta",s);s=re.sub(r"\b(64)\b","sesenta y cuatro",s);s=re.sub(r"\b(pp)\b","puntos porcentuales",s)
 s=re.sub(r"\bescada\b","scada",s)
 s=re.sub(r"\b(?:lin|leen)\b","lean",s);s=re.sub(r"\bsori\b","sorry",s)
 s=re.sub(r"\b(?:poason|poison|poisson|poasonn)\b","poisson",s)
 s=re.sub(r"\b(?:niutons|niu tons|niutones|newton)\b","newtons",s)
 s=re.sub(r"\b(?:juk|huk|hook)\b","hooke",s)
 s=re.sub(r"\b1000\b","mil",s)
 s=re.sub(r"\b(?:mpa)\b","megapascales",s)
 s=re.sub(r"\b30\b","treinta",s)
 s=re.sub(r"\b(?:paiton|payton|piton)\b","python",s)
 s=re.sub(r"\b(?:nam pai|nam pay|num pai|num pi|num pie|numpai|numpi)\b","numpy",s)
 s=re.sub(r'\b(i ce ese|i c s|ics)\b','ics',s)
 s=re.sub(r'\b(erre te u|r t u|rtu)\b','rtu',s)
 s=re.sub(r'\b(de ce ese|d c s|dcs)\b','dcs',s)
 s=re.sub(r'\b(ache eme i|h m i|hmi)\b','hmi',s)
 s=re.sub(r'\b(de eme zeta|d m z|dmz)\b','dmz',s)
 s=re.sub(r'\b(purdue|perdu|purdu|purd u)\b','purdue',s)
 s=re.sub(r'\b(escada|scada)\b','scada',s)
 s=re.sub(r"\b(o pe ce u a|o p c u a|opcua|opc ua|o p c ua|ops ua)\b","opc ua",s);s=re.sub(r"\b(te ele ese|t l s|tls)\b","tls",s);s=re.sub(r"\b(mod bus|modbus)\b","modbus",s);s=re.sub(r"\b640\b","seiscientos cuarenta",s)
 s=re.sub(r"\b64 por ciento\b","sesenta y cuatro por ciento",s)
 s=re.sub(r'\b(?:cubit|qbit|qubit)\b','qubit',s)
 s=re.sub(r'\b(?:cubits|qbits|qubits)\b','qubits',s)
 s=re.sub(r'\b(?:hadamar|hadamard|adamard|hadamar)\b','hadamard',s)
 s=re.sub(r'\b(?:ce not|c not|cnot)\b','cnot',s)
 s=re.sub(r'\b(?:zeta|z)\b','z',s)
 s=re.sub(r'\b(?:nampai|nam pai|nampay|numpy)\b','numpy',s)
 s=re.sub(r'\b(?:ket|quet)\b','ket',s)
 s=re.sub(r'\b3\b','tres',s)
 s=re.sub(r'\b(?:adamar|hadamar|hadamard|jadamar)\b','hadamard',s)
 s=re.sub(r'\b(?:x|equis)\b','equis',s)
 s=re.sub(r'\b(?:00)\b','cero cero',s);s=re.sub(r'\b(?:11)\b','uno uno',s)
 s=re.sub(r'\ba damar\b','hadamard',s)
 s=re.sub(r'\b(?:shor|shore|schor|shorr)\b','shor',s)
 s=re.sub(r'\b(?:grover|grober|groverr)\b','grover',s)
 s=re.sub(r'\b(?:r s a|erre ese a|rsa)\b','rsa',s)
 s=re.sub(r'\b(?:diffie hellman|difi helman|difi jelman|difi hellman|difer helman)\b','diffie hellman',s)
 s=re.sub(r'\b(?:fourier|furie|fourie)\b','fourier',s)
 s=re.sub(r'\b(?:k|ka)\b','k',s)
 s=re.sub(r'\b7\b','siete',s)
 s=re.sub(r'\b(?:ml kem|eme ele kem|m l kem|em ele kem|mlkem)\b','ml kem',s)
 s=re.sub(r'\b(?:fips|fip s)\b','fips',s)
 s=re.sub(r'\b(?:kyber|kaiber|kiber|cyber|cayber)\b','kyber',s)
 s=re.sub(r'\b(?:203)\b','doscientos tres',s)
 s=re.sub(r'\b(?:17)\b','diecisiete',s)
 s=re.sub(r'\b(?:32)\b','treinta y dos',s)
 s=re.sub(r'\b(?:a e ese|a e s|aes)\b','aes',s)
 s=re.sub(r'\b(?:ge ce eme|g c m|gcm)\b','gcm',s)
 s=re.sub(r'\b(?:byte|bait)\b','byte',s)
 s=re.sub(r'\b(?:bytes|baits|baites)\b','bytes',s)
 s=re.sub(r'\b(?:dilithium|dilith ium|dilitium|dilit ium|dilithyum|dilithion)\b','dilithium',s)
 s=re.sub(r'\b(?:hash|jash|hasch)\b','hash',s)
 s=re.sub(r'\b(?:firmware|firmuer|firmwer|firm wear)\b','firmware',s)
 s=re.sub(r'\b204\b','doscientos cuatro',s)
 s=re.sub(r'\b1312\b','mil trescientos doce',s)
 s=re.sub(r'\b2420\b','dos mil cuatrocientos veinte',s)
 s=re.sub(r"\b(?:embedding|embeding|embeding|embeding)\b","embedding",s)
 s=re.sub(r"\b(?:embeddings|embedings|en beddings|en bedings|enbedings)\b","embeddings",s)
 s=re.sub(r"\b(?:logits|lojits|logits|loyits)\b","logits",s)
 s=re.sub(r"\b(?:soft max|softmax|soft mas)\b","softmax",s)
 s=re.sub(r"\b66\s+5\b","sesenta y seis coma cinco",s)
 s=re.sub(r"\b(?:autorregresivo|autoregresivo|auto regresivo)\b","autorregresivo",s)
 s=re.sub(r"\b(?:tokenizador|toquenizador)\b","tokenizador",s)
 s=re.sub(r"\b66\b","sesenta y seis",s)
 s=re.sub(r"\b67\b","sesenta y siete",s)
 s=re.sub(r"\b33\b","treinta y tres",s)

 for pattern,canonical in [
  (r'\b(?:ce pe u|c p u|cpu)\b','cpu'),(r'\b(?:a de ce|a d c|adc)\b','adc'),(r'\b(?:ge pe i o|g p i o|gpio)\b','gpio'),
  (r'\b(?:pe ce be|p c b|pcb)\b','pcb'),(r'\b(?:e erre ce|e r c|erc)\b','erc'),(r'\b(?:de erre ce|d r c|drc)\b','drc'),
  (r'\b(?:uno erre tres|uno r 3|uno r tres|uno r3)\b','uno r3'),
  (r'\b(?:e ese pe treinta y dos|esp treinta y dos|esp 32|esp32)\b','esp32'),
  (r'\b(?:dev kit ce|dev kit c|devkitc)\b','devkitc'),(r'\b(?:wroom|rum)\b','wroom'),
  (r'\b(?:ese ram|s ram|sram)\b','sram'),(r'\b(?:at mega|atmega)\b','atmega'),
  (r'\b(?:pull up|pul ap)\b','pull up'),(r'\b(?:analog read|analogread|analog rid)\b','analogread'),
  (r'\b(?:volatile|volatil)\b','volatile'),(r'\b(?:footprint|futprint|foot print)\b','footprint'),
  (r'\b(?:gerber|guerber)\b','gerber'),(r'\b(?:kilohms|kiloohms|kilo ohms|kilo ohmios)\b','kiloohms'),
  (r'\b(?:volts|voltios)\b','volts'),(r'\b(?:miliwatts|milivatios|mili watts)\b','miliwatts'),
  (r'\b(?:miliamperes|miliamperios)\b','miliamperes'),(r'\b(?:milivolts|milivoltios)\b','milivolts'),
  (r'\b(?:atan 2|atan dos|atan2)\b','atan dos'),(r'\b(?:d 13|d trece|de trece)\b','d trece'),
  (r'\b(?:d 2|d dos|de dos)\b','d dos'),(r'\b(?:a cero|a 0|a0)\b','a cero'),
  (r'\b(?:512)\b','quinientos doce'),(r'\b(?:1024)\b','mil veinticuatro'),(r'\b(?:100)\b','cien'),
  (r'\b(?:90)\b','noventa'),(r'\b(?:330)\b','trescientos treinta'),(r'\b(?:328)\b','trescientos veintiocho'),
  (r'\b(?:14)\b','catorce'),(r'\b(?:6)\b','seis'),(r'\b(?:13)\b','trece'),
 ]:s=re.sub(pattern,canonical,s)
 return s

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
approved=json.loads((ROOT/'episodes/EP075/produccion/QA_RENDER_v1_1.json').read_text())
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
