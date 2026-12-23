from pathlib import Path
import json,subprocess,io,hashlib
from PIL import Image,ImageDraw
import numpy as np
root=Path(__file__).parent;out=root/'final_candidate';video=out/'EP014_NABLA_CORREGIDA.mp4'
plan=json.loads((out/'plan.json').read_text());bounds={i:(min(p['first_frame'] for p in plan['segments'] if p['scene']==i),max(p['last_frame_exclusive'] for p in plan['segments'] if p['scene']==i)) for i in range(1,10)}
sheets=[Image.new('RGB',(1080,1920),'#071c29') for _ in range(3)];rows=[]
for i,(a,b) in bounds.items():
 j=(a+b)//2
 expected=Image.open(out/f'frame_{i:02}_{j:04}.png').convert('RGB')
 if i==2:expected.paste(Image.open(out/'patch_nabla.png').convert('RGB'),(88,968))
 raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(j/30),'-i',str(video),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
 observed=Image.open(io.BytesIO(raw)).convert('RGB')
 mae=float(np.abs(np.asarray(expected,dtype=float)-np.asarray(observed,dtype=float)).mean())
 rows.append({'scene':i,'frame':j,'mae':mae,'shape':observed.size})
 assert observed.size==(1080,1920) and mae<10
 observed.save(out/f'qa_decoded_final_{i:02}.png')
 k=(i-1)%4;sheets[(i-1)//4].paste(observed.resize((540,960),Image.Resampling.LANCZOS),((k%2)*540,(k//2)*960))
 # second row placed at y960 to leave room for separate inspection labels if desired
for i,sheet in enumerate(sheets,1):sheet.save(out/f'QA_CONTACTO_CORREGIDO_{i}.jpg',quality=94)
(out/'QA_VISUAL_CORREGIDO.json').write_text(json.dumps(rows,indent=2));print(rows)
