"""Orpheus Rioplatense 1795 male: síntesis reproducible con control ASR."""
from pathlib import Path
import sys,hashlib, json, re, unicodedata, subprocess, argparse, wave
import numpy as np
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT))
from src.voz.orpheus import Orpheus
from faster_whisper import WhisperModel

a=argparse.ArgumentParser()
a.add_argument('--threads',type=int,default=7)
a.add_argument('--first',type=int,default=1)
a.add_argument('--last',type=int,default=99)
args=a.parse_args()
base=ROOT/'build/EP075';out=base/'voice';out.mkdir(parents=True,exist_ok=True)
model=ROOT/'build/voz/modelos'
cues=json.loads((Path(__file__).parent/'cues.json').read_text())
o=Orpheus(model/'model.gguf',model/'snac',hilos=args.threads)
asr=WhisperModel(str(model/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
mapping={'AES':'a e ese','ECB':'e ce be','CBC':'ce be ce','CFB':'ce efe be','OFB':'o efe be','CTR':'ce te erre','GCM':'ge ce eme','XOR':'equis or'}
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

medium=None
def asr_text(p, engine=None):
    audio=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ar','16000','-ac','1','-f','f32le','-']),dtype='<f4').copy()
    seg,_=(engine or asr).transcribe(audio,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
    l=list(seg); return ' '.join(s.text.strip() for s in l), [{'word':w.word,'start':w.start,'end':w.end} for s in l for w in s.words or []]
for i,c in enumerate(cues,1):
    if i<args.first or i>args.last:continue
    txt=c['text'];spoken=c['spoken'];p=out/f'voz_{i:02}.wav';j=p.with_suffix('.json')
    if p.exists() and j.exists():
        old=json.loads(j.read_text())
        if old['sha256']==hashlib.sha256(p.read_bytes()).hexdigest() and old['expected']==txt and (old.get('exact') or old.get('verified_medium')):
            print('RECOVER',i,flush=True);continue
    for attempt,(seed,variant) in enumerate([(42,spoken),(123,spoken),(917,spoken),(2026,txt)],1):
        try:
            result=o.sintetizar(variant,p,max_tokens=1050,semilla=seed,voz='male')
            transcript,words=asr_text(p)
            exact=normalize(txt)==normalize(transcript)
            result.update(expected=txt,spoken=variant,transcription=transcript,words=words,exact=exact,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
            j.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
            trials=out/'trials';trials.mkdir(exist_ok=True)
            import shutil
            shutil.copyfile(p,trials/f'voz_{i:02}_a{attempt}.wav');shutil.copyfile(j,trials/f'voz_{i:02}_a{attempt}.json')
            print('CUE',i,'PASS' if exact else 'REVIEW',txt,'=>',transcript,flush=True)
            if exact:break
            # A second ASR model is cheaper than repeatedly regenerating correct audio.
            if (model/'whisper-medium'/'VERIFIED').is_file():
                if medium is None: medium=WhisperModel(str(model/'whisper-medium'),device='cpu',compute_type='int8',cpu_threads=3)
                mt,mw=asr_text(p,medium)
                result['medium_transcription']=mt
                result['verified_medium']=normalize(txt)==normalize(mt)
                if result['verified_medium']:result['words']=mw
                j.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
                shutil.copyfile(j,trials/f'voz_{i:02}_a{attempt}.json')
                if result['verified_medium']:
                    print('MEDIUM PASS',i,mt,flush=True);break
        except Exception as e:
            print('RETAKE',i,seed,str(e),flush=True)
    else:
        print('ATTENTION',i,'requires medium verification or retake',flush=True)
