import subprocess,json,shutil
from pathlib import Path
from PIL import Image,ImageDraw
file=Path('media/videos/es001/960p24/ES001.mp4');dest=Path('ES001_preview.mp4');shutil.copy2(file,dest)
subprocess.run(['ffmpeg','-v','error','-i',str(dest),'-f','null','-'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(dest),'-frames:v','1','ES001_first_frame.png'],check=True)
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,r_frame_rate,nb_frames,duration','-of','json',str(dest)]));assert len(p['streams'])==1 and p['streams'][0]['codec_type']=='video'
times=json.loads(Path('ES001_boundaries.json').read_text());samples=[0]+[round(a+(b-a)*q,2)for a,b in zip(times[:-1],times[1:]) for q in [.15,.48,.90]]
sheet=Image.new('RGB',(4*270,((len(samples)+3)//4)*510),'#071A28');d=ImageDraw.Draw(sheet)
for i,t in enumerate(samples):
 path=f'/tmp/ES001_qa_{i}.png';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(dest),'-frames:v','1',path],check=True)
 im=Image.open(path).convert('RGB');assert im.size==(540,960)
 x=(i%4)*270;y=(i//4)*510;sheet.paste(im.resize((270,480)),(x,y));d.text((x+8,y+483),f'{t:.2f} s',fill='white')
sheet.save('ES001_contact_sheet.jpg',quality=90)
p.update(scene_boundaries_s=times,sample_times_s=samples,ffmpeg_decode='PASS');Path('ES001_qa_media.json').write_text(json.dumps(p,indent=2));print(p['streams'][0],times)
