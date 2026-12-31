import subprocess,json
from pathlib import Path
from PIL import Image,ImageDraw
video=Path('EP086_preview.mp4')
subprocess.run(['ffmpeg','-v','error','-y','-i',str(video),'-frames:v','1','first_frame.png'],check=True)
subprocess.run(['ffmpeg','-v','error','-i',str(video),'-f','null','-'],check=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,r_frame_rate,nb_frames,duration','-of','json',str(video)]))
assert len(probe['streams'])==1 and probe['streams'][0]['codec_type']=='video'
times=[0,2,6.5,9,11.5,15.5,18.5,21,24,26,30,34,37,40,45,49]
sheet=Image.new('RGB',(4*270,4*510),'#071A28'); d=ImageDraw.Draw(sheet)
for i,t in enumerate(times):
 path=f'/tmp/ep086_sample_{i}.png'
 subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(video),'-frames:v','1',path],check=True)
 im=Image.open(path).resize((270,480));x=(i%4)*270;y=(i//4)*510;sheet.paste(im,(x,y));d.text((x+8,y+484),f'{t:.1f} s',fill='white')
sheet.save('contact_sheet.jpg',quality=88)
probe['sample_times_s']=times;probe['ffmpeg_full_decode']='PASS';probe['no_audio']=True
Path('qa_media.json').write_text(json.dumps(probe,indent=2))
