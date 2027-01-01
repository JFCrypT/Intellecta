"""Mechanical, visual and per-scene decoded AAC transcription checks.
ASR is a text check, not proof of perfect human pronunciation."""
from pathlib import Path
import json,hashlib,subprocess as sp,math,re,unicodedata,difflib,sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from faster_whisper import WhisperModel
P=Path(__file__).resolve().parent.parent
model=WhisperModel(str(P/'source_assets/models/whisper-small'),device='cpu',compute_type='int8',cpu_threads=3,num_workers=1,local_files_only=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
 s=s.replace('10^-15','diez a la menos quince').replace('10⁻¹⁵','diez a la menos quince').replace('10 a la -15','diez a la menos quince')
 for a,b in [('35','treinta y cinco'),('90','noventa'),('20','veinte'),('15','quince'),('100','cien'),('10','diez'),('5','cinco'),('0','cero'),('2','dos')]:
  s=re.sub(r'(?<![\w.,])'+re.escape(a)+r'(?![\w.,])',b,s)
 return ' '.join(re.findall('[a-z0-9]+',s))
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
def img(p,t,out):
 sp.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1','-vf','scale=360:640',str(out)],check=True)
def asr(p,start,dur):
 b=sp.check_output(['ffmpeg','-v','error','-ss',str(start),'-i',str(p),'-t',str(dur),'-vn','-ar','16000','-ac','1','-f','f32le','-'])
 a=np.frombuffer(b,'<f4').copy()
 seg,_=model.transcribe(a,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=False)
 tx=' '.join(s.text.strip() for s in seg)
 return tx,float(np.max(abs(a))),float(np.sqrt(np.mean(a*a)))
for ep in ('EP085','EP086','EP087'):
 if len(sys.argv)>1 and ep not in sys.argv[1:]:continue
 d=P/'masters'/ep;v=d/f'{ep}_V4_MASTER.mp4';cover=d/f'{ep}_V4_PORTADA.png'
 rec=json.loads((d/'QA_PRELIM.json').read_text());assert sha(v)==rec['master_sha256'];assert sha(cover)==rec['cover_sha256']
 q=probe(v);vs=next(s for s in q['streams'] if s['codec_type']=='video');a=next(s for s in q['streams'] if s['codec_type']=='audio')
 assert (vs['width'],vs['height'],vs['r_frame_rate'],a['codec_name'])==(1080,1920,'30/1','aac')
 dur=float(q['format']['duration']);assert 0<dur<90
 marks=json.loads((P.parent/ep/'QA_VISUAL_NATIVE.json').read_text())['native_marks']
 guion=json.loads((P/'scripts'/f'{ep}_guion.json').read_text());start=0.;details=[];samples=[]
 for i,voice in enumerate(rec['voice']):
  j=json.loads((P/'voz'/ep/voice['take']).with_suffix('.json').read_text())
  new=max(round((marks[i+1]-marks[i])*30),math.ceil((j['duracion_s']+.38)*30));dt=new/30
  speech=asr(v,start+.10,min(dt-.10,j['duracion_s']+.20))
  expected=norm(guion[i]);actual=norm(speech[0])
  details.append(dict(scene=i+1,start_s=start,duration_s=dt,expected=guion[i],decoded_aac_asr=speech[0],normalized_expected=expected,normalized_asr=actual,ratio=difflib.SequenceMatcher(None,expected,actual).ratio(),exact_asr=expected==actual,peak=speech[1],rms=speech[2]))
  for frac in (.18,.55,.85):samples.append(min(dur-.08,start+dt*frac))
  start+=dt
 assert abs(start-dur)<.15
 # Contact sheet of all 18 sampled scenes + initial frame, 3 columns.
 times=[0.0]+samples
 grid=Image.new('RGB',(1080,math.ceil(len(times)/3)*668),'#101828');draw=ImageDraw.Draw(grid)
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
 for i,t in enumerate(times):
  f=d/f'_qa_frame_{i:02}.jpg';img(v,t,f)
  x=(i%3)*360;y=(i//3)*668;grid.paste(Image.open(f),(x,y));draw.text((x+8,y+643),f'{t:.2f} s',fill='white',font=font)
  f.unlink()
 site=d/f'{ep}_V4_FOTOGRAMAS.jpg';grid.save(site,quality=90)
 rec['decoded_aac_review']=details
 rec['contact_sheet_sha256']=sha(site)
 rec['duration_s']=dur
 rec['status']='PENDING_MANUAL_CHECK_OF_ASR_AND_VISUAL'
 (d/'QA_FINAL_V4.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2))
 print(ep, dur, [(x['scene'],x['ratio'],x['decoded_aac_asr']) for x in details],flush=True)
