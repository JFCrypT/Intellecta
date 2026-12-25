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
base=ROOT/'build/EP039';out=base/'voice';out.mkdir(parents=True,exist_ok=True)
model=ROOT/'build/voz/modelos'
cues=json.loads((Path(__file__).parent/'cues.json').read_text())
o=Orpheus(model/'model.gguf',model/'snac',hilos=args.threads)
asr=WhisperModel(str(model/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
mapping={'AES':'a e ese','ECB':'e ce be','CBC':'ce be ce','CFB':'ce efe be','OFB':'o efe be','CTR':'ce te erre','GCM':'ge ce eme','XOR':'equis or'}
def normalize(s):
    s=s.lower()
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    for k,v in mapping.items():
        for form in [v,v.replace(' ',''),k.lower()]:
            s=re.sub(r'\b'+re.escape(form)+r'\b',k.lower(),s)
    s=s.replace('128','ciento veintiocho').replace('ciento veinte y ocho','ciento veintiocho').replace('256','doscientas cincuenta y seis').replace('24','veinticuatro').replace('8','ocho').replace('1 hz','un hercio').replace(' hz',' hercios').replace(' hertz',' hercios').replace(' hertzs',' hercios').replace(' herzio',' hercio').replace(' hercios',' hercios')
    s=re.sub(r'\b0\b','cero',s);s=re.sub(r'\b2\b','dos',s)
    s=re.sub(r'\bene\b','n',s)
    return ' '.join(s.split())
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
    for attempt,(seed,variant) in enumerate([(42,txt),(123,txt),(917,spoken),(2026,txt)],1):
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
            if (model/'whisper-medium'/'model.bin').is_file():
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
