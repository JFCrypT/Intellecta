from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,io,hashlib,shutil
root=Path(__file__).parent
meta={}
for ep in ["EP054","EP055","EP056"]:
 p=root/"media/videos/cycle/960p24"/(ep+".mp4")
 r=subprocess.run(["ffmpeg","-v","error","-i",str(p),"-f","null","-"],check=True,capture_output=True)
 j=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-show_format","-of","json",str(p)]));v=next(x for x in j["streams"] if x["codec_type"]=="video")
 dur=float(j["format"]["duration"]);frames=int(v["nb_read_frames"])
 assert (v["width"],v["height"],v["r_frame_rate"])==(540,960,"24/1")
 assert not any(x["codec_type"]=="audio" for x in j["streams"])
 # Sample across all phases including transition intervals; every frame decoded fully.
 times=[0,.3]+[float(t) for t in range(2,int(dur),2)]+[dur-.24]
 w,h=190,338; cols=5; rows=(len(times)+cols-1)//cols
 out=Image.new("RGB",(w*cols,(h+22)*rows),"#071A28");d=ImageDraw.Draw(out)
 for i,t in enumerate(times):
  b=subprocess.check_output(["ffmpeg","-v","error","-ss",str(t),"-i",str(p),"-frames:v","1","-f","image2pipe","-vcodec","png","-"])
  im=Image.open(io.BytesIO(b)).convert("RGB");im.thumbnail((w,h))
  x,y=(i%cols)*w,(i//cols)*(h+22);out.paste(im,(x,y));d.text((x+5,y+h+4),f"{t:.2f}s",fill="white")
 out.save(root/"qa"/(ep+"_contact.jpg"),quality=90)
 dst=root/"media_final"/(ep+"_v3_preliminar.mp4");shutil.copy2(p,dst)
 meta[ep]={"duration_s":dur,"frames":frames,"pixel_width":v["width"],"pixel_height":v["height"],"fps":24,"audio":False,"bytes":int(j["format"]["size"]),"sha256":hashlib.sha256(dst.read_bytes()).hexdigest(),"samples_visual":times,"decoded_without_error":True}
for p in sorted((root/"CS022").glob("*.png")):
 im=Image.open(p);assert im.size==(1080,1350);im.verify()
 meta[p.stem]={"dimensions":[1080,1350],"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
(root/"qa"/"media_QA.json").write_text(json.dumps(meta,indent=2))
print(json.dumps(meta,indent=2))
