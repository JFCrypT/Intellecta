"""Original diagrams for Intellecta CS012. Run from this directory or any cwd."""
import sys, hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from style import *
DEST=Path(__file__).resolve().parent
CS="CS012"

def label(d,x,y,s,size=25,color=FG,bold=False):
    text(d,(x,y),s,size,color,bold,"mm")

def node(d,x,y,w,h,title,small=None,accent=TEAL):
    d.rounded_rectangle((x,y,x+w,y+h),radius=15,fill=BG,outline=accent,width=3)
    if small: 
        label(d,x+w/2,y+h/2-13,title,30,accent,True)
        label(d,x+w/2,y+h/2+20,small,23,FG)
    else:label(d,x+w/2,y+h/2,title,27,accent,True)

def arrowlabel(d,a,b,caption,color=TEAL):
    arrow(d,a,b,color,4,13)
    label(d,(a[0]+b[0])/2,(a[1]+b[1])/2-24,caption,22,MUTED)
def body(d,x,y,s,w=890,sz=30):
    return wrapped(d,(x,y),s,w,sz,FG,spacing=5)
def finish(im,i):export(im,CS,i,DEST)

# 1
im,d=page(CS,"Criptografía: ¿qué clave?","Cifrado simétrico y de clave pública",1,4,"CRIPTOGRAFÍA")
box(d,(60,260,1020,682),"01  SIMÉTRICA (CLAVE SECRETA)",TEAL)
body(d,85,325,"Alice y Bob comparten una clave secreta K. La misma clave sirve para cifrar y descifrar.")
node(d,85,425,230,92,"Cifrar","con K")
node(d,425,425,230,92,"C","cifrado",BLUE)
node(d,765,425,230,92,"Descifrar","con K")
arrowlabel(d,(315,471),(425,471),"envía",BLUE)
arrowlabel(d,(655,471),(765,471),"recibe",BLUE)
label(d,200,544,"Mensaje M",25,MUTED)
label(d,880,544,"Mensaje M",25,MUTED)
text(d,(85,581),"Ejemplo: AES-GCM",33,TEAL,True)
body(d,85,625,"Datos de archivos y tráfico de red.",890,28)
box(d,(60,705,1020,1242),"02  ASIMÉTRICA (CIFRADO)",BLUE)
body(d,85,770,"Bob tiene un par (e, d). Comparte e (pública) y conserva d (privada).")
node(d,85,885,230,104,"Cifrar","con e de Bob",BLUE)
node(d,425,885,230,104,"C","cifrado",BLUE)
node(d,765,885,230,104,"Descifrar","con d de Bob",GOLD)
arrowlabel(d,(315,937),(425,937),"envía",BLUE)
arrowlabel(d,(655,937),(765,937),"recibe",BLUE)
label(d,200,1015,"Mensaje M",25,MUTED)
label(d,880,1015,"Mensaje M",25,MUTED)
text(d,(85,1050),"Ejemplo: RSA-OAEP",33,BLUE,True)
body(d,85,1095,"Útil para datos pequeños. En protocolos híbridos, se establece una clave y luego se cifra con simétrica.",890,29)
finish(im,1)

# 2
im,d=page(CS,"No todo es cifrado","Primitivas distintas para objetivos distintos",2,4,"CRIPTOGRAFÍA")
cards=[
("CIFRADO AUTENTICADO (AEAD)","AES-GCM","Confidencialidad e integridad de datos.","Clave secreta y nonce único por clave.",TEAL),
("HASH CRIPTOGRÁFICO","SHA-256","Resumen sin clave de longitud fija.","Difícil hallar una preimagen; no autentica al emisor.",BLUE),
("CÓDIGO DE AUTENTICACIÓN (MAC)","HMAC-SHA-256","Integridad y autenticación entre quienes comparten la clave.","No cifra ni distingue qué titular de la clave lo generó.",GOLD),
("FIRMA DIGITAL","Ed25519","Se firma con la clave privada; se verifica con la pública.","Integridad y autenticidad si se confía en la clave pública.",RED)
]
for i,(title,ex,a,b,col) in enumerate(cards):
    y=260+i*245
    box(d,(60,y,1020,y+225),title,col)
    text(d,(85,y+65),ex,32,FG,True)
    end=wrapped(d,(85,y+112),a,900,28,FG,spacing=5)
    wrapped(d,(85,end+5),b,900,25,MUTED,spacing=4)
finish(im,2)

# 3
im,d=page(CS,"Acuerdo de clave: DH","Cómo llegar a un secreto compartido",3,4,"CRIPTOGRAFÍA")
box(d,(60,260,1020,810),"DIFFIE–HELLMAN EN CAMPO FINITO",TEAL)
label(d,540,334,"Parámetros públicos: p primo, g generador del grupo",25,FG)
node(d,90,385,345,90,"Alice","secreto a",TEAL)
node(d,645,385,345,90,"Bob","secreto b",GOLD)
label(d,263,503,"A = gᵃ mod p",31,TEAL,True)
label(d,817,503,"B = gᵇ mod p",31,GOLD,True)
arrow(d,(263,556),(817,556),TEAL,4,14);label(d,540,540,"A público",23,TEAL)
arrow(d,(817,607),(263,607),GOLD,4,14);label(d,540,591,"B público",23,GOLD)
node(d,90,640,345,91,"Bᵃ mod p","= gᵃᵇ mod p",TEAL)
node(d,645,640,345,91,"Aᵇ mod p","= gᵃᵇ mod p",GOLD)
label(d,540,771,"Mismo secreto s; nunca se envían a ni b.",27,FG,True)
box(d,(60,832,1020,1032),"DERIVACIÓN Y CIFRADO",BLUE)
node(d,85,893,220,79,"Secreto s",None,TEAL)
node(d,430,893,220,79,"KDF",None,BLUE)
node(d,775,893,220,79,"Clave(s) K",None,GOLD)
arrow(d,(305,932),(430,932));arrow(d,(650,932),(775,932))
label(d,540,1000,"Ejemplo: HKDF → claves de sesión para AEAD.",26,MUTED)
box(d,(60,1054,1020,1241),"IMPORTANTE: AUTENTICACIÓN",RED)
body(d,85,1113,"DH por sí solo no identifica al interlocutor: es vulnerable a un intermediario (MITM). Usá protocolos autenticados y parámetros validados.",890,28)
finish(im,3)

# 4: ejemplo original, solo educativo
im,d=page(CS,"DH: un ejemplo numérico","Aritmética modular de principio a fin",4,4,"CRIPTOGRAFÍA")
box(d,(60,260,1020,486),"01  Parámetros y números secretos",TEAL)
body(d,85,330,"p = 23, g = 5 (públicos). Alice elige a = 6; Bob elige b = 15.",890,31)
box(d,(60,508,1020,780),"02  Claves públicas",BLUE)
text(d,(85,580),"A = 5⁶ mod 23 = 8",37,TEAL,True)
text(d,(85,642),"B = 5¹⁵ mod 23 = 19",37,GOLD,True)
body(d,85,706,"Alice envía A a Bob y Bob envía B a Alice.",890,28)
box(d,(60,802,1020,1064),"03  Secreto compartido",GOLD)
text(d,(85,875),"Alice: 19⁶ mod 23 = 2",35,TEAL,True)
text(d,(85,937),"Bob: 8¹⁵ mod 23 = 2",35,GOLD,True)
body(d,85,997,"Coinciden: secreto compartido s = 2.",890,28)
box(d,(60,1086,1020,1242),"Solo didáctico",RED)
body(d,85,1150,"Estos números son muy pequeños e inseguros. En la práctica se usan parámetros validados, KDF y autenticación.",890,25)
assert pow(5,6,23)==8 and pow(5,15,23)==19
assert pow(19,6,23)==pow(8,15,23)==2
finish(im,4)
