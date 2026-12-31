from pathlib import Path
from PIL import Image,ImageDraw
import subprocess,json,hashlib,shutil
root=Path(__file__).parent; p=root/"media/videos/es003_v4/960p24/ES003v4.mp4"; out=root/"media_final/ES003_v4_preliminar.mp4"
subprocess.run(["ffmpeg","-v","error","-i",str(p),"-f","null","-"],check=True,capture_output=True)
j=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-show_format","-of","json",str(p)]))
v=next(x for x in j["streams"] if x["codec_type"]=="video");dur=float(j["format"]["duration"]);frames=int(v["nb_read_frames"])
assert (v["width"],v["height"],v["r_frame_rate"])==(540,960,"24/1");assert not any(x["codec_type"]=="audio" for x in j["streams"])
# First frame cover explicit, sample one per second for visual review, all frames separately decoded above.
dest=root/"qa";temp=dest/"samples";temp.mkdir(exist_ok=True)
subprocess.run(["ffmpeg","-v","error","-i",str(p),"-frames:v","1","-y",str(dest/"ES003_first_frame.png")],check=True)
subprocess.run(["ffmpeg","-v","error","-i",str(p),"-vf","fps=1,scale=270:480","-y",str(temp/"%03d.png")],check=True)
files=sorted(temp.glob("*.png"));w,h=270,480;groups=[]
for k in range(0,len(files),15):
 chunk=files[k:k+15];cols=5;rows=(len(chunk)+cols-1)//cols
 o=Image.new("RGB",(w*cols,(h+24)*rows),"#071A28");d=ImageDraw.Draw(o)
 for i,f in enumerate(chunk):
  im=Image.open(f).convert("RGB");x=(i%cols)*w;y=(i//cols)*(h+24);o.paste(im,(x,y));d.text((x+7,y+h+5),f"~{int(f.stem)-1}s",fill="white")
 name=f"ES003_contact_{k//15+1:02d}.jpg";o.save(dest/name,quality=89);groups.append(name)
shutil.copy2(p,out)
meta={"duration_s":dur,"frames":frames,"width":540,"height":960,"fps":24,"audio":False,"bytes":out.stat().st_size,"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),"decoded_without_error":True,"sampled_visual_frames":len(files),"contact_sheets":groups,"first_frame":"qa/ES003_first_frame.png"}
(dest/"media_QA.json").write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2))
