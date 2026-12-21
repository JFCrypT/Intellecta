import os, math, json, subprocess, time, wave
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve_continuous_are
from PIL import Image,ImageDraw,ImageFont
ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "build" / "EP001"
W,H,FPS=1080,1920,30
M,m,l,g=1.,.2,.65,9.81
A=np.array([[0,1,0,0],[0,0,-m*g/M,0],[0,0,0,1],[0,0,(M+m)*g/(M*l),0]])
B=np.array([[0],[1/M],[0],[-1/(M*l)]])
Q=np.diag([5.,1.,55.,3.]); R=np.array([[.5]])
K=np.linalg.solve(R,B.T@solve_continuous_are(A,B,Q,R)); z0=np.array([0.,0.,np.deg2rad(8),0.])
def dynamics(t,z,closed):
 x,v,a,w=z; u=float((-K@z)[0]) if closed else 0.
 ddx=(u+m*l*w*w*np.sin(a)-m*g*np.sin(a)*np.cos(a))/(M+m*np.sin(a)**2)
 return [v,ddx,w,(g*np.sin(a)-ddx*np.cos(a))/l]
def sim(c,T):
 s=solve_ivp(lambda t,z:dynamics(t,z,c),(0,T),z0,rtol=1e-10,atol=1e-12,dense_output=True); assert s.success; return s.sol
O=sim(False,.7); C=sim(True,7.)
CUES=[(0,4,'¿Cómo evitás que este péndulo se caiga?'),(4,8,'Sin control, una pequeña inclinación crece.'),(8,12,'La gravedad lo aleja del equilibrio.'),(12,16,'Medimos posición, inclinación y sus velocidades.'),(16,20,'El controlador calcula la fuerza necesaria.'),(20,24,'El carro se mueve para recuperar el equilibrio.'),(24,29,'Mirá cómo el ángulo converge hacia cero.'),(29,34,'Eso es realimentación: medir, calcular y actuar.')]
DURATION=34
WHITE='#F5F2E9'; TEAL='#24DCCC'; AMBER='#FFB547'; MUTED='#9CB5C0'; DIM='#365560'
FD=Path(os.environ.get('INTELLECTA_FONT_DIR','/usr/share/fonts/opentype/inter'))
fonts={s:ImageFont.truetype(str(FD/('Inter-Bold.otf' if s in [28,34,45,66,82] else 'Inter-Regular.otf')),s) for s in [23,25,28,34,39,45,48,66,82]}
def txt(d,xy,s,size=34,c=WHITE,anchor='la'): d.text(xy,s,font=fonts[size],fill=c,anchor=anchor)
def line(d,xy,c,w=3): d.line(xy,fill=c,width=w,joint='curve')
def rr(d,b,r,f,o=None,w=2): d.rounded_rectangle(b,radius=r,fill=f,outline=o,width=w)
def arrow(d,x1,y1,x2,y2,c,w=6):
 line(d,[(x1,y1),(x2,y2)],c,w); a=math.atan2(y2-y1,x2-x1); q=15; d.polygon([(x2,y2),(x2-q*math.cos(a-.55),y2-q*math.sin(a-.55)),(x2-q*math.cos(a+.55),y2-q*math.sin(a+.55))],fill=c)
def wrap(s,maxw,size):
 out=[]; cur=''
 for w in s.split():
  trial=(cur+' '+w).strip()
  if fonts[size].getlength(trial)>maxw and cur: out.append(cur);cur=w
  else:cur=trial
 return out+[cur]
y,x=np.mgrid[0:H,0:W]; glow=np.exp(-(((x-500)/650)**2+((y-770)/700)**2)); bg=np.stack([7+10*glow,19+29*glow,29+35*glow],axis=-1).astype('uint8'); base=Image.fromarray(bg); d=ImageDraw.Draw(base)
for gx in range(70,1020,54): line(d,[(gx,425),(gx,1040)],'#142F3C',1)
for gy in range(450,1041,54): line(d,[(70,gy),(1010,gy)],'#142F3C',1)
line(d,[(72,173),(1008,173)],DIM,2);d.ellipse((74,105,102,133),fill=TEAL);line(d,[(88,132),(88,150),(118,150)],TEAL,4);d.ellipse((113,145,123,155),fill=AMBER)
txt(d,(140,113),'INTELLECTA',34);txt(d,(1007,122),'01 / CONTROL',25,MUTED,'ra');txt(d,(72,1657),'SIMULACIÓN EDUCATIVA',23,MUTED);txt(d,(1008,1657),'EP. 001',23,MUTED,'ra')
r=48; sy,sx=np.mgrid[-r:r+1,-r:r+1]; zz=np.sqrt(np.maximum(0,1-(sx/r)**2-(sy/r)**2)); light=np.clip(-.4*sx/r-.55*sy/r+.73*zz,0,1); shine=np.exp(-((sx+15)**2+(sy+18)**2)/90); alpha=(((sx/r)**2+(sy/r)**2)<=1)*255
ball=Image.fromarray(np.stack([np.clip(112+143*light+60*shine,0,255),np.clip(57+131*light+90*shine,0,255),np.clip(17+54*light+130*shine,0,255),alpha],axis=-1).astype('uint8'),'RGBA')
HEAD=[('EL EQUILIBRIO','PUEDE SER INESTABLE'),('SIN CONTROL','EL ÁNGULO CRECE'),('LA GRAVEDAD','AMPLIFICA EL ERROR'),('MEDIR','EL ESTADO DEL SISTEMA'),('CALCULAR','LA FUERZA CORRECTORA'),('ACTUAR','MOVER EL CARRO'),('RECUPERAR','EL EQUILIBRIO'),('REALIMENTACIÓN','MEDIR · CALCULAR · ACTUAR')]
static=[]
for i,(a,b,cap) in enumerate(CUES):
 im=base.copy();d=ImageDraw.Draw(im);col=AMBER if i in (1,2) else TEAL
 txt(d,(72,208),HEAD[i][0],66);txt(d,(72,292),HEAD[i][1],39,col);rr(d,(72,351,1008,411),16,'#102B38','#294B59');txt(d,(92,381),'LAZO ABIERTO' if i in (1,2) else 'LAZO CERRADO' if i>=3 else 'PÉNDULO INVERTIDO',28,col,'lm');txt(d,(988,381),'MODELO NO LINEAL',23,MUTED,'rm')
 rr(d,(72,1440,950,1596),24,'#081923','#34525B'); lines=wrap(cap,820,48)
 for j,s in enumerate(lines):txt(d,(511,1518+(j-(len(lines)-1)/2)*57),s,48,WHITE,'mm')
 static.append(im)
def frame(t):
 i=next((i for i,(a,b,_) in enumerate(CUES) if a<=t<b),7); im=static[i].copy();d=ImageDraw.Draw(im);col=AMBER if i in (1,2) else TEAL
 if i==0:st=t/4*.1;z=O(st);u=0.
 elif i in (1,2):st=.1+(t-4)/8*.6;z=O(st);u=0.
 else:st=float(np.interp(t,[12,16,20,24,29,34],[0,.12,.35,2.2,5,7]));z=C(st);u=float((-K@z)[0])
 x,v,theta,omega=z;cx=int(540+x*(365/l));py=890;L=365;tx=int(cx+L*np.sin(theta));ty=int(py-L*np.cos(theta))
 d.ellipse((125,963,955,1031),fill='#06141D');d.polygon([(95,928),(950,928),(991,904),(136,904)],fill='#53737D');d.rectangle((95,928,950,954),fill='#263F4B');line(d,[(105,935),(942,935)],'#78909A',3)
 for px in range(145,940,68):line(d,[(px,909),(px-36,928)],'#35525D',2)
 for px in (102,945):rr(d,(px-8,906,px+12,967),5,'#334E59')
 for k in range(490,875,24):line(d,[(cx,k),(cx,k+9)],'#7D9BA4',2)
 a=math.degrees(theta);d.arc((cx-100,py-100,cx+100,py+100),270+min(0,a),270+max(0,a),fill=AMBER,width=6)
 line(d,[(cx+4,py+5),(tx+4,ty+5)],'#07151C',25);line(d,[(cx,py),(tx,ty)],'#6D909A',23);line(d,[(cx-4,py),(tx-4,ty)],'#E0E9E3',7);im.paste(ball,(tx-r,ty-r),ball);d=ImageDraw.Draw(im)
 rr(d,(cx-118,py-14,cx+118,py+59),20,'#126B70','#2EA3A4',3);d.polygon([(cx-105,py-14),(cx+96,py-14),(cx+118,py+5),(cx-118,py+5)],fill='#35C3B8');rr(d,(cx-67,py+9,cx+67,py+40),8,'#173F48','#268E91')
 for wx in (cx-75,cx+75):
  d.ellipse((wx-29,py+34,wx+29,py+92),fill='#07161F',outline='#526E7C',width=4);d.ellipse((wx-14,py+49,wx+14,py+77),fill='#8198A1');a2=x*12;line(d,[(wx-10*math.cos(a2),py+63-10*math.sin(a2)),(wx+10*math.cos(a2),py+63+10*math.sin(a2))],'#233C48',4)
 d.ellipse((cx-16,py-16,cx+16,py+16),fill=AMBER,outline='#FFE2A4',width=3)
 if i>=3 and abs(u)>.08:arrow(d,cx,1004,cx+int(np.clip(u*23,-155,155)),1004,TEAL);txt(d,(cx,1037),'F',25,TEAL,'mm')
 rr(d,(72,1070,1008,1398),24,'#0B202B','#294955');txt(d,(100,1101),'ÁNGULO θ',25,MUTED);txt(d,(100,1140),f'{np.rad2deg(theta):+.2f}°',82,col);txt(d,(980,1101),'FUERZA F',25,MUTED,'ra');txt(d,(980,1150),f'{u:+.2f} N',45,WHITE,'ra');line(d,[(100,1241),(980,1241)],DIM,2)
 if i in (3,4,5):
  for k,(lab,s) in enumerate(zip(['SENSOR','CONTROL','MOTOR'],['estado','LQR','fuerza'])):
   x0=100+k*303;rr(d,(x0,1260,x0+258,1346),12,'#16434A' if k==i-3 else '#122E3A',TEAL if k==i-3 else DIM,3);txt(d,(x0+129,1287),lab,28,TEAL if k==i-3 else WHITE,'mm');txt(d,(x0+129,1320),s,23,MUTED,'mm')
   if k<2:arrow(d,x0+264,1303,x0+297,1303,TEAL,3)
  line(d,[(835,1346),(835,1371),(229,1371),(229,1347)],DIM,3);arrow(d,229,1371,229,1347,TEAL,3)
 else:
  isopen=i<=2; T=.7 if isopen else 7.;limit=100 if isopen else 10.;xs=np.linspace(0,st,max(2,int(st*30)+2));ang=np.rad2deg((O if isopen else C)(xs)[2]);x0,x1=128,976;y0,y1=1260,1359;mid=(y0+y1)/2
  for k in range(5):xx=x0+(x1-x0)*k/4;line(d,[(xx,y0),(xx,y1)],'#26424E',2)
  line(d,[(x0,mid),(x1,mid)],'#59717A',2);pts=[(int(x0+(x1-x0)*s/T),int(mid-np.clip(a/limit,-1,1)*(y1-y0)/2)) for s,a in zip(xs,ang)];line(d,pts,col,5);px,yy=pts[-1];d.ellipse((px-6,yy-6,px+6,yy+6),fill=col);txt(d,(100,mid),'0',23,MUTED,'lm');txt(d,(128,1376),'0 s',23,MUTED,'lm');txt(d,(976,1376),f'{T:g} s · escala ±{limit:g}°',23,MUTED,'rm')
 if i==3:txt(d,(540,450),'REINICIO: MISMA INCLINACIÓN INICIAL',23,MUTED,'ma')
 if i==2:arrow(d,tx,ty+55,tx,ty+135,AMBER,5);txt(d,(tx-12,ty+125),'mg',25,AMBER,'rm')
 if i>=4:txt(d,(1008,450),f't sim. {st:.2f} s',23,MUTED,'ra')
 line(d,[(72,1629),(1008,1629)],DIM,3);line(d,[(72,1629),(72+936*t/DURATION,1629)],TEAL,5)
 return im
def stamp(s):return f'00:00:{s:02},000'
def assets():
 (P/'subtitles/subtitulos.srt').write_text('\n\n'.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{c}' for i,(a,b,c) in enumerate(CUES))+'\n',encoding='utf8')
 sr=44100;t=np.arange(sr*DURATION)/sr;fade=np.minimum(np.minimum(t/1.2,(DURATION-t)/1.2),1).clip(0,1);sig=(.045*np.sin(2*np.pi*110*t)+.025*np.sin(2*np.pi*164.81*t)+.012*np.sin(2*np.pi*220*t))*(.65+.35*np.sin(2*np.pi*.18*t))*fade
 for a,_,_ in CUES[1:]:
  ix=(t>=a)&(t<a+.2);tt=t[ix]-a;sig[ix]+=.024*np.sin(2*np.pi*660*tt)*np.exp(-tt*25)
 with wave.open(str(P/'media/ambiente.wav'),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((sig*32767).astype('<i2').tobytes())
 tt=np.linspace(0,7,701);zs=C(tt);os_=O(.7);poles=np.linalg.eigvals(A-B@K)
 qa={'model':'point mass, massless rod, no friction; ideal full-state feedback','parameters':{'M_kg':M,'m_kg':m,'l_m':l,'g_m_s2':g,'Q':Q.tolist(),'R':R.tolist()},'K':K.tolist(),'closed_poles':[[float(p.real),float(p.imag)] for p in poles],'initial_angle_deg':8,'open_angle_at_0_7s_deg':float(np.rad2deg(os_[2])),'closed_angle_at_7s_deg':float(np.rad2deg(zs[2,-1])),'closed_max_cart_m':float(np.max(abs(zs[0]))),'closed_max_force_N':float(np.max(abs(K@zs))),'tests':{'controllability_rank_4':bool(np.linalg.matrix_rank(np.hstack([np.linalg.matrix_power(A,i)@B for i in range(4)]))==4),'stable_closed_poles':bool(np.all(poles.real<0)),'open_diverges':bool(abs(os_[2])>z0[2]),'closed_converges':bool(abs(zs[2,-1])<np.deg2rad(.05)),'finite_states':bool(np.isfinite(zs).all())}}
 assert all(qa['tests'].values());(P/'qa/simulacion_qa.json').write_text(json.dumps(qa,indent=2));np.savetxt(P/'simulation/simulacion.csv',np.column_stack([tt,zs.T,(-K@zs).ravel()]),delimiter=',',header='t_s,x_m,v_m_s,theta_rad,omega_rad_s,F_N',comments='')
if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser(description='Render remoto del episodio EP001')
 parser.add_argument('--preview',action='store_true')
 parser.add_argument('--output-dir',type=Path,default=P)
 args=parser.parse_args();P=args.output_dir.resolve()
 for subdir in ('media','qa','simulation','subtitles','storyboard'):
  (P/subdir).mkdir(parents=True,exist_ok=True)
 start=time.monotonic();assets()
 if args.preview:
  for t in [1,7,11,14,18,22,27,33]:frame(t).resize((540,960)).save(P/f'storyboard/preview_{t}.png')
 else:
  cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-i',str(P/'media/ambiente.wav'),'-c:v','libx264','-preset','ultrafast','-crf','19','-pix_fmt','yuv420p','-threads','4','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',str(P/'media/Intellecta_EP001_preliminar.mp4')]
  p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for n in range(DURATION*FPS):p.stdin.write(frame(n/FPS).tobytes())
  p.stdin.close();assert p.wait()==0;(P/'qa/render_seconds.txt').write_text(f'{time.monotonic()-start:.3f}\n')
