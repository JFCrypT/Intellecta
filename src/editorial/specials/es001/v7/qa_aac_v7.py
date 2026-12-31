import pathlib,json,subprocess,sys,numpy as np
from faster_whisper import WhisperModel
P=pathlib.Path(__file__).resolve().parent
S=json.loads((P/'schedule.json').read_text());M=P.parent.parent/'specials_master_runtime/modelos/whisper-small';m=WhisperModel(str(M),device='cpu',compute_type='int8',cpu_threads=3,num_workers=1,local_files_only=True)
out=[]
for b in S['blocks']:
 s=b['voice_start'];e=b['voice_end'];st=max(0,s-.05);t=e-st+.08
 a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(st),'-i',str(P/(sys.argv[1] if len(sys.argv)>1 else 'ES001_V7_MASTER_NARRATIVO.mp4')),'-t',str(t),'-ar','16000','-ac','1','-f','f32le','-']),'<f4').copy()
 seg,_=m.transcribe(a,language='es',beam_size=5,condition_on_previous_text=False,vad_filter=False)
 row={'id':b['id'],'expected':b['text'],'decoded_AAC':' '.join(q.text.strip()for q in seg)};out.append(row);print(row,flush=True);(P/'QA_AAC_V7.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
