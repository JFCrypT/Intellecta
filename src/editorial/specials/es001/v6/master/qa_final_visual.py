import pathlib,subprocess,json,hashlib,math
import numpy as np
from PIL import Image,ImageDraw
P=pathlib.Path(__file__).resolve().parent;p=P/'ES001_V6_MASTER.mp4';src=P/'approved/ES001_v6r3_preliminar.mp4'
j=json.load(open(P/'QA_FINAL_PRELIM.json'));probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(p)]))['streams']
v=next(x for x in probe if x['codec_type']=='video');a=next(x for x in probe if x['codec_type']=='audio')
assert int(v['nb_read_frames'])==1295 and (v['width'],v['height'],v['avg_frame_rate'])==(1080,1920,'24/1')
assert a['codec_name']=='aac' and a['sample_rate']=='48000'
subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','null','-'],check=True)
def pcm(path):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ac','2','-ar','48000','-f','f32le','-']),'<f4').reshape(-1,2)
raw=pcm(p);ref=pcm(P/'mezcla.wav');n=min(len(raw),len(ref));r=float(np.corrcoef(raw[:n].ravel(),ref[:n].ravel())[0,1]);peak=float(np.max(abs(raw)))
assert r>.99 and peak<.97
# Verify first decoded frame == extracted first-frame cover exactly.
raw_frame=subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
assert raw_frame==Image.open(P/'ES001_PORTADA_FRAME0.png').convert('RGB').tobytes()
times=[0]+[(x['start']+x['end'])/2 for x in j['caption_cues']]
sheet=Image.new('RGB',(216*4,404*math.ceil(len(times)/4)),'#071324');d=ImageDraw.Draw(sheet)
for i,t in enumerate(times):
 x=(i%4)*216;y=(i//4)*404
 f=pathlib.Path('/tmp')/f'ES001_master_{i:02d}.png'
 subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1','-vf','scale=216:384',str(f)],check=True)
 sheet.paste(Image.open(f),(x,y));d.text((x+4,y+385),f'{t:.2f}s',fill='white')
sheet.save(P/'contact_sheet_final.jpg',quality=95)
q={'status':'PASS decode, dimensions, duration, audio correlation/peak, first-frame cover; visual inspection pending','frames':1295,'duration_s':1295/24,'resolution':'1080x1920','fps':24,'decoded_audio_correlation':r,'decoded_peak':peak,'audio_samples':len(raw),'reference_audio_samples':len(ref),'subtitle_count':len(j['caption_cues']),'subtitle_max_cps':max(x['chars_per_s']for x in j['caption_cues']),'visual_samples':times}
(P/'QA_FINAL_VISUAL.json').write_text(json.dumps(q,indent=2));print(q)
