import json, re, subprocess, hashlib
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
root=Path(__file__).resolve().parent
vid=root/"media/videos/EP085_v3/960p24/EP085_v3_PRELIMINAR.mp4"
p=root/"EP085_v3_PRELIMINAR.mp4"
if not p.exists() or p.read_bytes()!=vid.read_bytes(): p.write_bytes(vid.read_bytes())
probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames","-show_entries","format=duration,size","-of","json",str(p)]))
times=[0,.6,2,3.5,6.7,9.7,12.6,14.6,17.6,21.6,24.1,26.9,29.8,31.8,34.9,38.6,40.7,43.4,46.4,48.8]
w,h=180,320;cols=5; rows=4
canvas=Image.new("RGB",(cols*w,rows*(h+22)),"#152432"); d=ImageDraw.Draw(canvas)
for i,t in enumerate(times):
    data=subprocess.check_output(["ffmpeg","-v","error","-ss",str(t),"-i",str(p),"-frames:v","1","-vf",f"scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"])
    assert len(data)==w*h*3
    x=i%cols*w; y=i//cols*(h+22)
    canvas.paste(Image.frombytes("RGB",(w,h),data),(x,y));d.text((x+5,y+h+4),f"{t:g} s",fill="white")
canvas.save(root/"EP085_contact_sheet.jpg",quality=96)
subprocess.run(["ffmpeg","-v","error","-y","-i",str(p),"-frames:v","1",str(root/"EP085_00_portada.png")],check=True)
raw=subprocess.check_output(["ffmpeg","-v","error","-i",str(p),"-t","2","-vf","scale=180:320","-f","rawvideo","-pix_fmt","gray","-"])
ar=np.frombuffer(raw,np.uint8).reshape(-1,320,180).astype(np.float32); delta=np.abs(np.diff(ar[:,75:220,10:170],axis=0)).mean((1,2))
marks=[{"scene":a,"start_s":float(b)} for a,b in re.findall(r"MARK\|([^|]+)\|(\d+\.\d+)",(root/"render.log").read_text(errors="replace"))]
for x,y in zip(marks,marks[1:]):x["end_s"]=y["start_s"]
result={"probe":probe,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"first_second_moving_frames":int(sum(delta[:24]>.1)),"contact_sheet_sample_seconds":times,"scene_marks":marks,"cover_sha256":hashlib.sha256((root/"EP085_00_portada.png").read_bytes()).hexdigest(),"status":"Decoded, visually inspect contact sheet"}
(root/"QA_EP085_visual.json").write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
