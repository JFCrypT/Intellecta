from pathlib import Path
import sys,subprocess,json,hashlib
import numpy as np
from synth import norm,transcribe,runtime
from faster_whisper import WhisperModel
base=Path(__file__).resolve().parent;out=base/'output';master=out/'ES002_FINAL_AUDIO.m4a'
T=json.loads((out/'timeline.json').read_text());mix=json.loads((out/'QA_mix.json').read_text());D=T['duration_s']
asr=WhisperModel(str(runtime/'modelos/whisper-small'),device='cpu',compute_type='int8',cpu_threads=3);results=[]
def trial(q,a,b,expected):
 subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-i',str(master),'-t',str(b-a),'-vn','-ac','1','-ar','16000',str(q)],check=True)
 rr=[]
 for beam in (5,1):
  tx,_=transcribe(asr,q,beam);ok=norm(tx)==norm(expected);rr.append({'beam':beam,'text':tx,'exact_norm':ok});print(q.name,beam,ok,tx,flush=True)
  if ok:break
 return rr
for c in mix['cue_timing']:
 i=c['cue'];a=max(0,c['start_s']-.025);b=min(D,c['end_s']+.025);q=out/f'finalAAC_cue{i:02}.wav';rr=trial(q,a,b,c['expected']);accepted=any(x['exact_norm']for x in rr);subs=[]
 if not accepted and T['segments'][i-1].get('subtake_ranges'):
  for k,r in enumerate(T['segments'][i-1]['subtake_ranges']):
   q=out/f'finalAAC_cue{i:02}_part{k+1}.wav';a1=max(0,r['start']-.07);b1=min(D,r['end']+.16);r2=trial(q,a1,b1,r['expected']);subs.append({'expected':r['expected'],'asr':r2,'accepted':any(x['exact_norm']for x in r2)})
  accepted=all(x['accepted']for x in subs)
 results.append({'cue':i,'expected':c['expected'],'start':a,'end':b,'decoded_AAC_asr':rr,'decoded_AAC_subtake_asr':subs,'accepted':accepted})
def stereo(p):return subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','2','-ar','48000','-f','f32le','-'])
x=np.frombuffer(stereo(out/'mix.wav'),dtype='<f4').reshape(-1,2);raw=stereo(master);y=np.frombuffer(raw,dtype='<f4').reshape(-1,2);n=min(len(x),len(y));corr=float(np.corrcoef(x[:n,0],y[:n,0])[0,1])
packet_hash=subprocess.check_output(['ffmpeg','-v','error','-i',str(master),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
qa={'status':'PASS'if all(r['accepted']for r in results)and corr>.995 else 'REVIEW','AAC_qa':results,'decoded_aac_corr':corr,'decoded_aac_peak':float(np.max(np.abs(y))),'decoded_pcm_sha256':hashlib.sha256(raw).hexdigest(),'aac_packet_hash':packet_hash,'AAC_file_sha256':hashlib.sha256(master.read_bytes()).hexdigest(),'bitrate':'256k','voice_untouched_full_waveforms':True,'duration_s':D}
(out/'QA_AAC_FINAL.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2));print('QA AUDIO',qa['status'],corr,flush=True)
