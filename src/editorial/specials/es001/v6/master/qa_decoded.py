import pathlib,subprocess,json,hashlib,numpy as np
from faster_whisper import WhisperModel
P=pathlib.Path(__file__).resolve().parent;R=P.parent.parent/'specials_master_runtime';M=R/'modelos';master=P/'ES001_V6_MASTER.mp4'
meta=json.loads((P/'QA_FINAL_PRELIM.json').read_text());rows=meta['voice_cues'];result=[]
asr=WhisperModel(str(M/'whisper-small'),device='cpu',compute_type='int8',cpu_threads=3,num_workers=1,local_files_only=True)
for row in rows:
 st=max(0,row['start']-.08);dur=row['end']-st+.14
 raw=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(st),'-i',str(master),'-t',str(dur),'-ar','16000','-ac','1','-f','f32le','-']),dtype='<f4').copy()
 seg,_=asr.transcribe(raw,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=False)
 s=' '.join(x.text.strip()for x in seg);result.append({'scene':row['scene'],'expected':row['expected'],'raw_ASR':row['transcript'],'decoded_AAC_ASR':s})
 print(result[-1],flush=True)
(P/'QA_AAC_ASR.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
