from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np
from simulation import constellation
O=Path("CS036");O.mkdir(exist_ok=True)
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9EB2C4';D='#294455'; PANEL='#102B3B'
REG='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(n,b=False):return ImageFont.truetype(BOLD if b else REG,n)
def tx(d,s,x,y,size=37,c=W,b=False,anchor='la',maxw=958):
    f=F(size,b)
    while d.textlength(s,font=f)>maxw and size>20:size-=1;f=F(size,b)
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
def paragraph(d,s,x,y,size=28,c=M,maxw=940,leading=40):
    lines=[];l=''
    for word in s.split():
        z=(l+' '+word).strip()
        if d.textlength(z,font=F(size))>maxw and l:lines.append(l);l=word
        else:l=z
    if l:lines.append(l)
    for i,l in enumerate(lines):tx(d,l,x,y+i*leading,size,c,maxw=maxw)
    return y+len(lines)*leading
def card(d,y,h,title,col=C):
    d.rounded_rectangle((55,y,1025,y+h),radius=24,fill=PANEL,outline=D,width=2)
    tx(d,title,81,y+21,31,col,True,maxw=915)
def base(n,title,subtitle):
    im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im)
    tx(d,"INTELLECTA  /  COMUNICACIONES DIGITALES",60,32,23,C,True)
    tx(d,"CS036  ·  MODULACIONES",60,70,27,M)
    d.line((60,116,1020,116),fill=D,width=2)
    tx(d,title,60,146,54,W,True);tx(d,subtitle,60,220,32,M)
    d.line((60,1274,1020,1274),fill=D,width=2)
    tx(d,"CONOCIMIENTO EN MOVIMIENTO",60,1292,23,M);tx(d,f"{n:02d}/04",1020,1292,23,M,anchor='ra')
    return im,d
BITS=[1,0,1,1]
def waveform(d,kind,x,y,w,h):
    p=lambda t,v:(x+w*t/4,y-h*v)
    d.line([p(0,0),p(4,0)],fill=D,width=2)
    for k,b in enumerate(BITS):
        if k:d.line([p(k,-1),p(k,1)],fill=D,width=2)
        u=np.linspace(0,1,150)
        v=b*np.cos(2*np.pi*4*u) if kind=='ASK' else np.cos(2*np.pi*(4 if b else 2)*u) if kind=='FSK' else np.cos(2*np.pi*4*u+np.pi*b)
        d.line([p(k+a,z) for a,z in zip(u,v)],fill=C if kind!='PSK' else A,width=4)
def const(d,k,cx,cy,r):
    c,l=constellation(k);s=r/1.25;p=lambda z:(cx+s*z.real,cy-s*z.imag)
    d.line((cx-r,cy,cx+r,cy),fill=M,width=2);d.line((cx,cy-r,cx,cy+r),fill=M,width=2)
    tx(d,'I',cx+r+8,cy+10,23,M);tx(d,'Q',cx+10,cy-r-7,23,M)
    col=C if k==2 else A
    for z,lab in zip(c,l):
        x,y=p(z);d.ellipse((x-7,y-7,x+7,y+7),fill=col)
        tx(d,''.join(map(str,lab)),x,y+13,19,W,anchor='ma',maxw=65)
im,d=base(1,"ASK, FSK y PSK","01 / Parámetro modificado · bits 1011")
for y,kind,formula,desc in [
(283,'ASK','s_b(t) = A_b cos(2π f_c t)','Amplitud discreta. OOK: cero o amplitud A.'),
(580,'FSK','s_b(t) = A cos(2π f_b t + φ_b)','Frecuencia discreta. BFSK: dos estados.'),
(877,'PSK','s_b(t) = A cos(2π f_c t + φ_b)','Fase discreta. BPSK: 0 y π.')]:
    card(d,y,273,kind)
    tx(d,formula,82,y+66,36,W);tx(d,desc,82,y+112,26,M)
    waveform(d,kind,91,y+210,884,42)
tx(d,"La moduladora cambia un parámetro de la portadora.",60,1197,29,A,b=True);tx(d,"T de símbolo = 1 ms · 4 kHz / 2 kHz (FSK)",60,1237,24,M)
im.save(O/'CS036_01.png')
im,d=base(2,"Constelaciones I–Q","02 / Bits por símbolo")
card(d,283,205,"SÍMBOLO COMPLEJO");tx(d,"s = I + jQ",82,344,49,W);tx(d,"I: eje real     Q: eje imaginario",82,411,31,M)
card(d,516,489,"QPSK",C);tx(d,"16-QAM",685,537,31,A,True)
const(d,2,299,748,145);const(d,4,762,748,145)
tx(d,"QPSK: (±1 ± j)/√2 · cuatro fases",82,920,27,W)
tx(d,"16-QAM: I,Q ∈ {−3,−1,1,3}/√10",82,964,27,W)
card(d,1025,215,"TASAS BRUTAS Y NORMALIZACIÓN",A)
tx(d,"R_b = R_s log₂ M  ·  E_s = 1",82,1082,38,W);tx(d,"1 Mbaud → 2 y 4 Mbit/s · sin sobrecarga",82,1138,29,M)
tx(d,"Gray por eje (16-QAM): 00, 01, 11, 10",82,1187,29,M)
tx(d,"M: número de símbolos; R_s: baud; R_b: bit/s.",60,1245,23,M)
im.save(O/'CS036_02.png')
im,d=base(3,"BER y canal AWGN","03 / Comparación a igual energía de bit")
card(d,283,259,"ESTIMADOR BER")
tx(d,"P_b = N_err / N_b",82,341,47,W);tx(d,"25 / 10.000 = 0,0025 = 0,25 %",82,409,36,A)
tx(d,"Contar bits, no símbolos.",82,477,30,M)
card(d,562,263,"AWGN COMPLEJO")
tx(d,"r = s + n",82,625,47,W);tx(d,"n_I, n_Q ~ N(0, N₀/2)",82,691,40,W)
tx(d,"Ruido independiente por eje.",82,759,29,M)
card(d,845,385,"NORMALIZACIÓN",A)
tx(d,"γ_b = E_b/N₀ = 10^(dB/10)",82,905,40,W)
tx(d,"E_s = 1  ·  k = log₂ M",82,974,38,W)
tx(d,"E_b = 1/k  ·  N₀ = 1/(k γ_b)",82,1033,38,W)
paragraph(d,"Para comparar BER por bit, fijamos E_b/N₀; no E_s/N₀. A igual γ_b, N₀ cambia con k.",82,1103,29,M)
im.save(O/'CS036_03.png')
im,d=base(4,"Simulación reproducible","04 / Recepción y resultados")
card(d,283,241,"DETECCIÓN COHERENTE")
tx(d,"ŝ = arg min |r − c|²   (c ∈ C)",82,346,45,W)
paragraph(d,"Punto más cercano. Etiquetas Gray, bits equiprobables y sin codificación.",82,418,29,M)
card(d,544,213,"QPSK TEÓRICA")
tx(d,"P_b = Q(√(2 γ_b))",82,612,48,W)
tx(d,"Q: cola gaussiana estándar. Sin FEC.",82,682,29,M)
card(d,777,271,"16-QAM TEÓRICA EXACTA",A)
tx(d,"P_b = [3Q(u) + 2Q(3u) − Q(5u)]/4",82,843,42,W)
tx(d,"u = √(0,8 γ_b)",82,910,41,W)
tx(d,"Gray cuadrada y AWGN coherente.",82,975,29,M)
paragraph(d,"Monte Carlo: 200.000 símbolos/punto, semilla 20261227. Sin sincronización imperfecta, interferencia ni fading.",60,1084,29,M)
tx(d,"6 dB: QPSK 0,00248  ·  16-QAM 0,02800",60,1200,29,A,True)
im.save(O/'CS036_04.png')
