import sys,subprocess,json,shutil
from pathlib import Path
from PIL import Image,ImageDraw
ep=sys.argv[1]; file=Path(f'media/videos/{ep.lower()}/960p24/{ep}.mp4'); dest=Path(f'{ep}_preview.mp4');shutil.copy2(file,dest)
subprocess.run(['ffmpeg','-v','error','-i',str(dest),'-f','null','-'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(dest),'-frames:v','1',f'{ep}_first_frame.png'],check=True)
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,r_frame_rate,nb_frames,duration','-of','json',str(dest)]));assert len(p['streams'])==1 and p['streams'][0]['codec_type']=='video'
times=json.loads(Path(f'{ep}_boundaries.json').read_text());samples=[0]+[round(a+(b-a)*q,2) for a,b in zip(times[:-1],times[1:]) for q in [.4,.88]]
sheet=Image.new('RGB',(4*270,((len(samples)+3)//4)*510),'#071A28'); d=ImageDraw.Draw(sheet)
for i,t in enumerate(samples):
 path=f'/tmp/{ep}_qa_{i}.png';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(dest),'-frames:v','1',path],check=True)
 x=(i%4)*270;y=(i//4)*510;sheet.paste(Image.open(path).resize((270,480)),(x,y));d.text((x+8,y+483),f'{t:.2f} s',fill='white')
sheet.save(f'{ep}_contact_sheet.jpg',quality=88)
p.update(scene_boundaries_s=times,sample_times_s=samples,ffmpeg_decode='PASS');Path(f'{ep}_qa_media.json').write_text(json.dumps(p,indent=2));print(ep,p['streams'][0],times)
