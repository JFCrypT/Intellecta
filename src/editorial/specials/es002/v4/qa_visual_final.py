import subprocess, pathlib
from PIL import Image,ImageDraw
p=pathlib.Path('previews/ES002_v4_FINAL.mp4')
frames=pathlib.Path("frames_qa_final");frames.mkdir(exist_ok=True)
times=[0,.7,1.58,2.3,3.25,4.3,4.45,4.6,5.15,6,7.4,8.8,10.2,12.25,13.8,15.2,16.8,18.5,20.5,22.5,23.1,23.5,24.4,26.5,28.2,30.1,31.8,33.8,35.8,37.1,38.7,40,41.7,43.2,44.65]
for j,t in enumerate(times):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1',str(frames/f'{j:02}.png')],check=True)
for k in range(0,len(times),8):
    n=min(8,len(times)-k); im=Image.new('RGB',(4*270,2*506),'#10171c');d=ImageDraw.Draw(im)
    for j,t in enumerate(times[k:k+n]):
        f=Image.open(frames/f'{k+j:02}.png').convert('RGB').resize((270,480)); x=(j%4)*270;y=(j//4)*506
        im.paste(f,(x,y));d.text((x+8,y+484),f'{t:.2f} s',fill='white')
    im.save(f'contact_final_{k//8}.jpg',quality=90)
