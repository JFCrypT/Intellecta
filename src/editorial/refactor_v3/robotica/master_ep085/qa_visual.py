import pathlib,subprocess as sp,json,hashlib,numpy as np
from PIL import Image,ImageDraw
O=pathlib.Path(__file__).resolve().parent;R=O.parent;old=R.parent/'ep085/EP085_v3_PRELIMINAR.mp4';new=O/'EP085_V3_VISUAL.mp4'
oldm=[0,5.833333,13.666667,22.875,30.375,39.083333,49.166667]
newm=[0,5.833333,13.666667,22.9,30.366667,39.066667,49]
def pic(p,t,w=216,h=384):
 raw=sp.check_output(['ffmpeg','-threads','1','-v','error','-ss',str(t),'-i',str(p),'-frames:v','1','-vf',f'scale={w}:{h}','-pix_fmt','rgb24','-f','rawvideo','-']);return np.frombuffer(raw,np.uint8).reshape(h,w,3)
pts=[(0,0)]+[(oldm[i]+(oldm[i+1]-oldm[i])*f,newm[i]+(newm[i+1]-newm[i])*f) for i in range(6) for f in (.25,.75)]
M=Image.new('RGB',(216*8,408*4),'#152432');d=ImageDraw.Draw(M);err=[]
for k,(a,b) in enumerate(pts):
 x,y=pic(old,a),pic(new,b);err.append(float(np.mean(abs(x.astype('int16')-y.astype('int16')))));X=k%4*432;Y=k//4*408
 M.paste(Image.fromarray(x),(X,Y));M.paste(Image.fromarray(y),(X+216,Y));d.text((X+2,Y+384),f'approved {a:.2f}s',fill='white');d.text((X+218,Y+384),f'native {b:.2f}s',fill='white')
M.save(O/'comparacion_visual.jpg',quality=93)
ys=np.arange(88,376,2);mx=np.zeros((6,len(ys)));sums=mx.copy();counts=np.zeros(6,int);n=0
proc=sp.Popen(['ffmpeg','-threads','1','-v','error','-i',str(new),'-vf','scale=270:480','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
while True:
 raw=proc.stdout.read(270*480*3)
 if not raw:break
 assert len(raw)==270*480*3;a=np.frombuffer(raw,np.uint8).reshape(480,270,3);t=n/30;n+=1
 i=min(5,np.searchsorted(newm,t,side='right')-1)
 if t<newm[i]+.17 or t>newm[i+1]-.08:continue
 bright=(a[:,10:260].max(2)>90).sum(1);cum=np.r_[0,bright.cumsum()];occ=(cum[ys+9]-cum[ys-9])/(18*250)
 mx[i]=np.maximum(mx[i],occ);sums[i]+=occ;counts[i]+=1
 assert n<=1470
assert proc.wait()==0 and n==1470
b=[]
for i in range(6):
 score=mx[i]+.25*sums[i]/counts[i]+.004*(ys<240);k=int(np.argmin(score));b.append({'scene':i+1,'y_center':int(ys[k]*4),'max_bright_occupancy':float(mx[i,k]),'frames':int(counts[i])})
out={'status':'PASS' if max(err)<3 else 'REVIEW','native_marks':newm,'approved_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'native_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'decoded_frames':n,'paired_frame_rgb_mae':err,'caption_bands':b}
(O/'QA_VISUAL_NATIVE.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
