from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,io,hashlib,shutil,sys
root=Path(__file__).parent
meta={}
for ep in sys.argv[1:] or ["EP076","EP077","EP078"]:
 p=root/"media/videos/agentes_v3/960p24"/(ep+".mp4")
 subprocess.run(["ffmpeg","-v","error","-i",str(p),"-f","null","-"],check=True,capture_output=True)
 j=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-show_format","-of","json",str(p)]));v=next(x for x in j["streams"] if x["codec_type"]=="video")
 dur=float(j["format"]["duration"]);frames=int(v["nb_read_frames"])
 assert (v["width"],v["height"],v["r_frame_rate"])==(540,960,"24/1");assert not any(x["codec_type"]=="audio" for x in j["streams"])
 times=[0,.3]+[float(t) for t in range(1,int(dur),1)]+[dur-.18];w,h=190,338;cols=5;rows=(len(times)+cols-1)//cols
 out=Image.new("RGB",(w*cols,(h+20)*rows),"#071A28");d=ImageDraw.Draw(out)
 for i,t in enumerate(times):
  b=subprocess.check_output(["ffmpeg","-v","error","-ss",str(t),"-i",str(p),"-frames:v","1","-f","image2pipe","-vcodec","png","-"])
  im=Image.open(io.BytesIO(b)).convert("RGB");im.thumbnail((w,h));x,y=(i%cols)*w,(i//cols)*(h+20);out.paste(im,(x,y));d.text((x+5,y+h+3),f"{t:.2f}s",fill="white")
 out.save(root/"qa"/(ep+"_contact.jpg"),quality=89)
 dest=root/"media_final"/(ep+"_v3_preliminar.mp4");shutil.copy2(p,dest)
 meta[ep]={"duration_s":dur,"frames":frames,"pixel_width":540,"pixel_height":960,"fps":24,"audio":False,"bytes":dest.stat().st_size,"sha256":hashlib.sha256(dest.read_bytes()).hexdigest(),"samples_visual":times,"decoded_without_error":True}
for p in sorted((root/"CS029").glob("*.png")):
 im=Image.open(p);assert im.size==(1080,1350);im.verify();meta[p.stem]={"dimensions":[1080,1350],"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
f=root/"qa"/"media_QA.json";old=json.loads(f.read_text()) if f.exists() else {};old.update(meta);f.write_text(json.dumps(old,indent=2));print(json.dumps(meta,indent=2))
