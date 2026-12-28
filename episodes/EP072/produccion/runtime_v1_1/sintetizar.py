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
base=ROOT/'build/EP072';out=base/'voice';out.mkdir(parents=True,exist_ok=True)
model=ROOT/'build/voz/modelos'
cues=json.loads((Path(__file__).parent/'cues.json').read_text())
o=Orpheus(model/'model.gguf',model/'snac',hilos=args.threads)
asr=WhisperModel(str(model/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3)
mapping={'AES':'a e ese','ECB':'e ce be','CBC':'ce be ce','CFB':'ce efe be','OFB':'o efe be','CTR':'ce te erre','GCM':'ge ce eme','XOR':'equis or'}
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
