from pathlib import Path
import json,subprocess
from PIL import Image,ImageDraw
root=Path(".")
result={}
for ep in ['EP048','EP049','EP050']:
    src=root/'media/videos/integration_v3/960p24'/f'{ep}.mp4'
    dest=root/f'{ep}_preview.mp4'
    import shutil;shutil.copy2(src,dest)
    subprocess.run(['ffmpeg','-v','error','-i',str(dest),'-f','null','-'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(dest),'-frames:v','1',f'{ep}_first_frame.png'],check=True)
    pr=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,r_frame_rate,nb_frames,duration','-of','json',str(dest)]))
    times=json.loads((root/f'{ep}_boundaries.json').read_text())
    samples=[0]
    for a,b in zip(times[:-1],times[1:]): samples.extend([a+(b-a)*.40,a+(b-a)*.88])
    samples=sorted(set(round(t,2) for t in samples))
    sheet=Image.new('RGB',(4*270,((len(samples)+3)//4)*510),'#071A28');d=ImageDraw.Draw(sheet)
    for i,t in enumerate(samples):
        p=f'/tmp/{ep}_comms_{i}.png';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(dest),'-frames:v','1',p],check=True)
        img=Image.open(p).resize((270,480));x=(i%4)*270;y=(i//4)*510;sheet.paste(img,(x,y));d.text((x+8,y+482),f'{t:.1f} s',fill='white')
    sheet.save(f'{ep}_contact_sheet.jpg',quality=88)
    assert len(pr['streams'])==1 and pr['streams'][0]['codec_type']=='video'
    pr['sample_times_s']=samples;pr['scene_boundaries_s']=times;pr['ffmpeg_decode']='PASS';result[ep]=pr
sheet=Image.new('RGB',(1620,1350),'#071A28')
for i,p in enumerate(sorted(Path('CS020').glob('*.png'))):
    im=Image.open(p);assert im.size==(1080,1350);sheet.paste(im.resize((540,675)),((i%3)*540,(i//3)*675))
sheet.save('CS020_contact_sheet.jpg',quality=92)
Path('qa_media.json').write_text(json.dumps(result,indent=2))
print(json.dumps({ep:{'duration':v['streams'][0]['duration'],'frames':v['streams'][0]['nb_frames'],'boundaries':v['scene_boundaries_s']} for ep,v in result.items()},indent=2))
