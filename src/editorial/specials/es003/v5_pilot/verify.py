from pathlib import Path
import subprocess,json,hashlib,numpy as np
from PIL import Image,ImageDraw
from toy_llm_v4 import D,compute,TOKENS
r=Path('media/videos/ES003_v5_pilot/960p24/ES003v5.mp4');out=Path('ES003_v5_pilot_final.mp4');out.write_bytes(r.read_bytes())
subprocess.run(['ffmpeg','-v','error','-i',str(out),'-f','null','-'],check=True)
j=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_format','-show_streams','-of','json',str(out)]));v=j['streams'][0];t=float(j['format']['duration']);assert 8<=t<=10 and (v['width'],v['height'],v['r_frame_rate'])==(540,960,'24/1') and len(j['streams'])==1
p=D['probs']; checks={"p_sum_1":abs(float(sum(p))-1)<1e-12,"argmax_si":int(np.argmax(p))==4 and TOKENS[4]==' sí',"u_085_no":int(np.searchsorted(p.cumsum(),.85))==5 and TOKENS[5]==' no',"display_rounding":round(100*p[4],1)==62.9 and round(100*p[5],1)==23.1 and round(100*sum(p[:4]),1)==14.0,"arc_fractions":abs(sum([sum(p[:4]),p[4],p[5]])-1)<1e-12,"same_distribution":np.array_equal(D['probs'],compute()['probs'])};assert all(checks.values())
subprocess.run(['ffmpeg','-v','error','-i',str(out),'-vf','fps=2,scale=270:480,tile=5x4','-frames:v','1','-y','qa/contact_final.jpg'],check=True)
subprocess.run(['ffmpeg','-v','error','-i',str(out),'-frames:v','1','-y','qa/first_frame.png'],check=True)
q=dict(status='PASS',checks={k:bool(v) for k,v in checks.items()},duration_s=t,frames=int(v['nb_read_frames']),width=v['width'],height=v['height'],fps=24,audio=False,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),bytes=out.stat().st_size,probabilities=[float(x) for x in p],visual_qa='pending human inspect contact');Path('qa/qa.json').write_text(json.dumps(q,indent=2));print(json.dumps(q,indent=2))
