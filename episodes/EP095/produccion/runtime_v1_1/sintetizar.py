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
base=ROOT/'build/EP095';out=base/'voice';out.mkdir(parents=True,exist_ok=True)
model=ROOT/'build/voz/modelos'
cues=json.loads((Path(__file__).parent/'cues.json').read_text())
o=Orpheus(model/'model.gguf',model/'snac',hilos=args.threads)
asr=WhisperModel(str(model/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
mapping={'AES':'a e ese','ECB':'e ce be','CBC':'ce be ce','CFB':'ce efe be','OFB':'o efe be','CTR':'ce te erre','GCM':'ge ce eme','XOR':'equis or'}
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
