from PIL import Image,ImageDraw
import subprocess,json,pathlib,hashlib,io
p=pathlib.Path(__file__).resolve().parent.parent
out=Image.new('RGB',(1456,3*340),'#101921');d=ImageDraw.Draw(out);meta={}
for r,f in enumerate(sorted((p/'previews').glob('*.mp4'))):
 m=json.loads(subprocess.check_output(['ffprobe','-v','quiet','-print_format','json','-show_streams','-show_format',str(f)]));dur=float(m['format']['duration']);streams=m['streams'];v=[s for s in streams if s['codec_type']=='video'][0]
 assert (v['width'],v['height'],v['r_frame_rate'])==(540,960,'24/1')
 assert len(streams)==1 and streams[0]['codec_type']=='video'
 subprocess.check_call(['ffmpeg','-v','error','-xerror','-i',str(f),'-f','null','-'])
 meta[f.name]={'duration_s':dur,'frames':int(v['nb_frames']),'width':v['width'],'height':v['height'],'fps':24,'audio_streams':0,'full_decode':'PASS','sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
 for i,t in enumerate([0]+[dur*(j+.55)/7 for j in range(7)]):
  b=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(f),'-frames:v','1','-vf','scale=174:309','-f','image2pipe','-vcodec','png','-']);im=Image.open(io.BytesIO(b));out.paste(im,(i*182,r*340+23));d.text((i*182+3,r*340+3),f'{f.stem} · {t:.1f}s',fill='white')
out.save(p/'contact_sheet_videos.jpg',quality=94)
cs=Image.new('RGB',(1080,900),'#101921')
for i,f in enumerate(sorted((p/'cs043').glob('*.png'))):
 im=Image.open(f);assert im.size==(1080,1350);meta[f.name]={'width':1080,'height':1350,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()};im.thumbnail((350,438));cs.paste(im,((i%3)*360,(i//3)*450))
cs.save(p/'contact_sheet_cs.jpg',quality=94);(p/'QA_media.json').write_text(json.dumps(meta,indent=2))
print(json.dumps(meta,indent=2))
print('checks',json.loads((p/'QA_checks.json').read_text())['count'])
