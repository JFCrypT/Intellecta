from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np, math, io
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
OUT=Path(__file__).resolve().parent
BG='#071A28'; PANEL='#102B3D'; LINE='#234455'; CY='#35E4DE'; AM='#FFC66D'; BL='#83CFFF'; WH='#F5FAFF'; MUT='#A8BCCB'; RED='#FB8794'
fonts='/usr/share/fonts/truetype/dejavu/'
def f(n,b=False):return ImageFont.truetype(fonts+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
def txt(x,y,t,n=29,c=WH,b=False,anch=None):D.text((x,y),t,font=f(n,b),fill=c,anchor=anch)
def matxt(x,y,s,sz=30,c=WH,maxwidth=940):
    q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=sz),dpi=120,format='png',color=c);q.seek(0);p=Image.open(q).convert('RGBA')
    a=np.array(p);rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));opacity=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*opacity).astype('uint8');p=Image.fromarray(a)
    if p.width>maxwidth:p=p.resize((maxwidth,int(p.height*maxwidth/p.width)),Image.Resampling.LANCZOS)
    IM.alpha_composite(p,(x,y))
def rect(box,fill=PANEL,outline=LINE,r=24):D.rounded_rectangle(box,r,fill=fill,outline=outline,width=2)
def line(a,b,c=LINE,w=3):D.line((a,b),fill=c,width=w)
def arrow(a,b,c=CY,w=5,head=16):
    a=np.array(a);b=np.array(b);v=b-a;n=np.linalg.norm(v);u=v/n;per=np.array([-u[1],u[0]]);line(tuple(a),tuple(b),c,w)
    D.polygon([tuple(b),tuple(b-u*head+per*head*.42),tuple(b-u*head-per*head*.42)],fill=c)
def header(n,t,sub):
    global IM,D
    IM=Image.new('RGBA',(1080,1350),BG);D=ImageDraw.Draw(IM)
    logo=Image.open(OUT.parent/'source/original_sources/flat/CS012_01.png').convert('RGBA').crop((60,42,101,89))
    a=np.array(logo);bg=a[0,0,:3];diff=np.max(np.abs(a[:,:,:3].astype(int)-bg),axis=2);a[:,:,3]=np.where(diff>24,255,0).astype('uint8');logo=Image.fromarray(a).resize((34,39),Image.Resampling.LANCZOS);IM.alpha_composite(logo,(55,36))
    txt(103,42,'INTELLECTA  /  CRIPTOGRAFÍA',24,CY,True);txt(1024,42,f'CS012  •  {n}/4',24,MUT,False,'ra')
    txt(55,103,t,46,WH,True);txt(55,169,sub,27,MUT);line((55,220),(1025,220),LINE,2)
def footer(t):line((55,1286),(1025,1286),LINE,2);txt(55,1300,t,21,MUT)
def save(n):IM.convert('RGB').save(OUT/f'CS012_v3.0_{n:02}.png')
def rows(lines,x,y,n=26,c=WH,step=43):
    for i,t in enumerate(lines):txt(x,y+i*step,t,n,c)
def key(x,y,c,label):
    D.ellipse((x-34,y-18,x+2,y+18),outline=c,width=5);line((x+2,y),(x+44,y),c,5);line((x+31,y),(x+31,y+11),c,5);line((x+44,y),(x+44,y+14),c,5)
    txt(x+4,y+40,label,21,c,True,'mm')
def lock(x,y,c):
    D.arc((x-25,y-36,x+25,y+15),180,360,fill=c,width=5);D.rounded_rectangle((x-36,y-12,x+36,y+36),8,outline=c,width=5)
    D.ellipse((x-4,y+5,x+4,y+13),fill=c);line((x,y+12),(x,y+21),c,3)
def block(x,y,w,h,title,sub,c=CY):
    rect((x-w/2,y-h/2,x+w/2,y+h/2),BG,c,16)
    txt(x,y-15,title,27,c,True,'mm');txt(x,y+19,sub,21,WH,False,'mm')

header(1,'Criptografía: ¿qué clave?','Cifrado simétrico y de clave pública')
rect((55,247,1025,721));txt(80,265,'01  SIMÉTRICA · CLAVE SECRETA',27,CY,True)
rows(['Alice y Bob comparten K. La misma clave permite','cifrar y descifrar el mensaje M.'],80,313,28,step=37)
key(226,425,CY,'K secreta');key(854,425,CY,'K secreta')
block(220,536,244,86,'Cifrar','Alice: M con K',CY);block(540,536,244,86,'C + etiqueta','nonce público',BL);block(860,536,244,86,'Descifrar','verifica → M',CY)
arrow((342,536),(414,536),CY,5);arrow((662,536),(734,536),CY,5)
txt(80,617,'Ejemplo: AES-GCM',28,CY,True);txt(80,658,'Archivos y tráfico de red · cifrado autenticado.',26,WH)
rect((55,745,1025,1254));txt(80,764,'02  ASIMÉTRICA · CIFRADO',27,BL,True)
rows(['Bob tiene un par de claves. Comparte la pública','(exponente e); conserva la privada (exponente d).'],80,812,27,step=37)
key(220,924,BL,'Pública de Bob');key(858,924,AM,'Privada de Bob')
block(220,1030,244,86,'Cifrar','M con pública',BL);block(540,1030,244,86,'C','cifrado',BL);block(860,1030,244,86,'Descifrar','privada → M',AM)
arrow((342,1030),(414,1030),BL);arrow((662,1030),(734,1030),BL)
txt(80,1090,'Ejemplo: RSA-OAEP',28,BL,True);rows(['Datos pequeños. En protocolos híbridos se establece','una clave y luego se cifra con criptografía simétrica.','RSA incluye también el módulo n en las claves.'],80,1134,26,step=35)
footer('La criptografía simétrica y asimétrica cumplen funciones complementarias.');save(1)

header(2,'No todo es cifrado','Cuatro primitivas, distintos objetivos')
def card(y,h,title,algorithm,body,c,diag):
    rect((55,y,1025,y+h));txt(78,y+17,title,24,c,True);txt(78,y+58,algorithm,32,WH,True)
    for i,t in enumerate(body):txt(78,y+110+i*35,t,25,MUT if i else WH)
    # small diagram right side high, not over body
    if diag=='aead':
        lock(865,y+54,c);txt(865,y+105,'C + tag',20,c,True,'mm')
    elif diag=='hash':
        for j,z in enumerate([CY,BL,AM]):
            line((791,y+35+j*15),(847,y+50),z,3)
        arrow((847,y+50),(903,y+50),c);txt(914,y+50,'256',22,c,True,'lm')
    elif diag=='mac':
        key(858,y+47,c,'K y M');txt(927,y+47,'tag',18,c,True,'mm')
    elif diag=='sig':
        key(856,y+47,c,'privada');txt(936,y+47,'firma',18,c,True,'mm')
card(245,240,'CIFRADO AUTENTICADO · AEAD','AES-GCM',['Confidencialidad e integridad de los datos.','Clave secreta y nonce único por clave.'],CY,'aead')
card(500,240,'HASH CRIPTOGRÁFICO','SHA-256',['Resumen sin clave de longitud fija: 256 bits.','Difícil hallar una preimagen; no autentica al emisor.'],BL,'hash')
card(755,240,'CÓDIGO DE AUTENTICACIÓN · MAC','HMAC-SHA-256',['Integridad y autenticación entre titulares de K.','No cifra ni distingue qué titular lo generó.'],AM,'mac')
card(1010,242,'FIRMA DIGITAL','Ed25519',['Se firma con privada; se verifica con pública.','Integridad y autenticidad si se confía en la pública.'],RED,'sig')
footer('Una primitiva no sustituye a otra: elegí según la propiedad requerida.');save(2)

header(3,'Acuerdo de clave: DH','Secreto compartido sin transmitir los secretos')
rect((55,247,1025,835))
txt(80,264,'DIFFIE–HELLMAN EN CAMPO FINITO',27,CY,True)
txt(80,308,'Parámetros públicos: p primo, g generador del grupo.',27,WH)
rect((81,367,448,444),BG,CY,16);rect((632,367,999,444),BG,AM,16)
txt(265,385,'Alice · secreto a',27,CY,True,'mm');txt(815,385,'Bob · secreto b',27,AM,True,'mm')
matxt(105,470,r'A=g^a\ \mathrm{mod}\ p',28,CY,maxwidth=335);matxt(657,470,r'B=g^b\ \mathrm{mod}\ p',28,AM,maxwidth=335)
arrow((259,557),(820,557),CY,6);txt(540,528,'A público',23,CY,True,'mm')
arrow((820,621),(259,621),AM,6);txt(540,592,'B público',23,AM,True,'mm')
rect((81,665,448,753),BG,CY,16);rect((632,665,999,753),BG,AM,16)
matxt(112,673,r'B^a\ \mathrm{mod}\ p',21,CY,maxwidth=310);matxt(112,711,r'=g^{ab}\ \mathrm{mod}\ p',20,CY,maxwidth=310);matxt(666,673,r'A^b\ \mathrm{mod}\ p',21,AM,maxwidth=310);matxt(666,711,r'=g^{ab}\ \mathrm{mod}\ p',20,AM,maxwidth=310)
txt(540,792,'Mismo secreto s; a y b nunca se envían.',27,WH,True,'mm')
rect((55,855,1025,1058));txt(80,876,'DERIVACIÓN Y CIFRADO',25,BL,True)
block(220,978,230,75,'Secreto s','entrada',CY);block(540,978,230,75,'HKDF','KDF',BL);block(860,978,230,75,'Clave(s) K','sesión AEAD',AM)
arrow((335,978),(425,978),CY);arrow((655,978),(745,978),CY)
rect((55,1080,1025,1255));txt(80,1098,'IMPORTANTE: AUTENTICACIÓN',26,RED,True)
rows(['DH solo no identifica al interlocutor: es vulnerable a','un intermediario (MITM). Usá protocolos autenticados','y parámetros validados.'],80,1140,26,step=34)
footer('DH acuerda un secreto, KDF deriva claves y AEAD protege datos.');save(3)

header(4,'DH: ejemplo numérico','Aritmética modular de principio a fin')
rect((55,245,1025,400));txt(80,263,'01  PARÁMETROS PÚBLICOS',26,CY,True)
matxt(80,310,r'p=23,\quad g=5',34,CY)
txt(550,325,'Alice: a = 6',27,CY,True);txt(790,325,'Bob: b = 15',27,AM,True)
txt(550,364,'Secretos privados',20,MUT)
rect((55,420,1025,775))
txt(80,438,'02  VALORES PÚBLICOS',26,BL,True)
rect((82,495,458,578),BG,CY,16);rect((622,495,998,578),BG,AM,16)
matxt(96,514,r'A=5^6\ \mathrm{mod}\ 23=8',26,CY,maxwidth=350);matxt(634,514,r'B=5^{15}\ \mathrm{mod}\ 23=19',26,AM,maxwidth=350)
arrow((270,630),(810,630),CY,6);txt(540,602,'Alice → Bob: A = 8',24,CY,True,'mm')
arrow((810,704),(270,704),AM,6);txt(540,676,'Bob → Alice: B = 19',24,AM,True,'mm')
rect((55,795,1025,1054));txt(80,814,'03  SECRETO COMPARTIDO',26,AM,True)
matxt(85,860,r'\mathrm{Alice}:\ 19^6\ \mathrm{mod}\ 23=2',31,CY)
matxt(85,929,r'\mathrm{Bob}:\ 8^{15}\ \mathrm{mod}\ 23=2',31,AM)
txt(80,1007,'Coinciden: s = 2.',29,WH,True);lock(904,920,CY)
rect((55,1075,1025,1254));txt(80,1097,'SOLO DIDÁCTICO',27,RED,True)
rows(['Estos números son muy pequeños e inseguros. En la','práctica usá parámetros validados, derivación KDF','y autenticación. s sin derivar no es una clave de sesión.'],80,1141,26,step=35)
footer('El cálculo es exacto; los parámetros pequeños no son seguros.');save(4)
contact=Image.new('RGB',(1080,1350),BG)
for i in range(4):contact.paste(Image.open(OUT/f'CS012_v3.0_{i+1:02}.png').resize((540,675),Image.Resampling.LANCZOS),((i%2)*540,(i//2)*675))
contact.save(OUT/'CS012_contact.jpg',quality=95)
