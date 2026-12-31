from PIL import Image
from pathlib import Path
import subprocess,json,sys
for p in sorted(Path('videos').glob('*.mp4')):
 if len(sys.argv)>1 and p.stem!=sys.argv[1]:continue
 duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)]))
 out=Path('qa')/f'{p.stem}_contact.jpg'
 subprocess.run(['ffmpeg','-loglevel','error','-threads','1','-i',str(p),'-vf',f'fps=18/{duration},scale=180:320,tile=6x3','-frames:v','1','-y',str(out)],check=True)
out=Image.new('RGB',(1500,375),'#071A28')
for i,p in enumerate(sorted(Path('CS045').glob('*.png'))):
 im=Image.open(p);im.thumbnail((300,375));out.paste(im,(i*300,0))
out.save('qa/CS045_contact.jpg',quality=90)
