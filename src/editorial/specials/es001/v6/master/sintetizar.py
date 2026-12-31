import sys,os,json,hashlib,pathlib,subprocess,re,unicodedata,difflib,time,zipfile
import numpy as np
from faster_whisper import WhisperModel
from orpheus import Orpheus
P=pathlib.Path(__file__).resolve().parent
R=P.parent.parent/'specials_master_runtime'
O=P/'voice';O.mkdir(exist_ok=True)
M=R/'modelos'
def sha(p):return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
    s=re.sub(r'\b22\s*[.,]\s*4\b','veintidos coma cuatro',s)
    for a,b in [('270','doscientos setenta'),('54','cincuenta y cuatro'),('36','treinta y seis'),('18','dieciocho'),('3','tres'),('1','un')]:s=re.sub(r'\b'+a+r'\b',b,s)
    s=re.sub(r'\b(?:te ce pe|t c p|tcp|tecepe)\b','tcp',s)
    s=re.sub(r'\b(?:de te ene|d t n|dtn|detene)\b','dtn',s)
    s=re.sub(r'\b(?:mega bit|megabits|megabit)\b','megabit',s)
    s=re.sub(r'\b(?:mega bytes|mega byte|megabyte|megabytes)\b','megabytes',s)
    s=re.sub(r'\b(?:rele|relay)\b','rele',s)
    return ' '.join(re.findall(r'[a-z0-9]+',s))
if len(sys.argv)>1:
 wanted=[int(x)for x in sys.argv[1].split(',')]
else:wanted=list(range(1,9))
seeds=[int(x)for x in os.environ.get('SEEDS','42,1337,2026,777').split(',')]
rows=json.loads((P/'guion.json').read_text())
motor=Orpheus(M/'model.gguf',M/'snac',hilos=8)
wh=WhisperModel(str(M/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3,num_workers=1,local_files_only=True)
ap={}
if (P/'voice_approval.json').exists():ap=json.loads((P/'voice_approval.json').read_text())
for row in rows:
    i=row['scene'];k=str(i)
    if i not in wanted or (k in ap and ap[k].get('pass') and not os.environ.get('FORCE')):continue
    for seed in seeds:
        dst=O/f'voz_{i:02}_{seed}.wav'
        try:
            m=motor.sintetizar(row['spoken'],dst,semilla=seed,voz='male')
        except Exception as e:
            print('SYNTH_FAIL',i,seed,str(e),flush=True);continue
        raw=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(dst),'-ar','16000','-ac','1','-f','f32le','-']),dtype='<f4').copy()
        seg,_=wh.transcribe(raw,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=False)
        seq=list(seg);tx=' '.join(x.text.strip() for x in seq);words=[{'word':w.word,'start':w.start,'end':w.end,'probability':w.probability}for x in seq for w in x.words]
        ex=norm(row['spoken']);actual=norm(tx);ratio=difflib.SequenceMatcher(None,ex,actual).ratio()
        tempo=max(1,m['duracion_s']/(row['end']-row['start']-.34))
        # Text must match exactly after limited normalization; other variants need human-model review.
        ok=(ex==actual and tempo<=1.16)
        q=m|{'sha256':sha(dst),'scene':i,'expected':row['spoken'],'display':row['display'],'transcription':tx,'words':words,'normalized_expected':ex,'normalized_asr':actual,'ratio':ratio,'tempo_required':tempo,'pass':ok,'take':dst.name}
        dst.with_suffix('.json').write_text(json.dumps(q,ensure_ascii=False,indent=2))
        print('ASR_RESULT',json.dumps({a:q[a]for a in ['scene','semilla','duracion_s','transcription','ratio','tempo_required','pass']},ensure_ascii=False),flush=True)
        if ok:
            ap[k]=q;(P/'voice_approval.json').write_text(json.dumps(ap,ensure_ascii=False,indent=2))
            with zipfile.ZipFile(P/f'ES001_voice_checkpoint_{i:02}.zip','w',zipfile.ZIP_DEFLATED)as z:
                z.write(P/'voice_approval.json','voice_approval.json');z.write(P/'guion.json','guion.json');z.write(P/'sintetizar.py','sintetizar.py')
                for v in ap.values():
                    p=O/v['take'];z.write(p,'voice/'+p.name);z.write(p.with_suffix('.json'),'voice/'+p.with_suffix('.json').name)
            break
    else:
        # Never invent acceptance; preserve actual takes and continue to other independent phrases.
        print('UNAPPROVED',i,flush=True)
print('APPROVED',sorted(ap),flush=True)
