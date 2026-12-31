from manim import *
import numpy as np
config.frame_width=9;config.frame_height=16;config.background_color="#071A28"
BG="#071A28";C="#35E4DE";A="#FFC66D";FG="#F5F8FA";M="#9CB8C6";G="#9DEB75";P="#F687BE";E="#315568";PN="#102B3B"
def T(s,size=36,col=FG,w=7.85,font="DejaVu Sans"):
 o=Text(str(s),font=font,font_size=size,color=col,line_spacing=.9)
 if o.width>w:o.scale_to_fit_width(w)
 return o
def title(a,b):return VGroup(T(a,49),T(b,44,C)).arrange(DOWN,buff=.1).move_to([0,6.2,0])
def block(lines,y=-4.5,size=35,col=FG):
 return VGroup(*[T(i,size,col)for i in lines]).arrange(DOWN,buff=.2).move_to([0,y,0])
def box(s,x,y,w=6.8,h=.82,col=C,size=35):
 r=RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_width=2.5,stroke_color=col,fill_color=PN,fill_opacity=1).move_to([x,y,0]);return VGroup(r,T(s,size,FG,w-.12).move_to(r))
def head(s,ep,a,b):
 s.add(T("INTELLECTA",22,M).move_to([-2.9,7.38,0]),T(ep,22,M,w=3.1).move_to([2.6,7.38,0]));h=title(a,b);s.add(h);return h
def swap(s,h,r,a,b):
 nh=title(a,b);s.play(FadeOut(h),FadeOut(r),run_time=.18);s.play(FadeIn(nh),run_time=.2);return nh
def labels(s,lines,y=-4.5,size=35,col=FG):
 r=block(lines,y,size,col);s.play(FadeIn(r,shift=UP*.15),run_time=.4);return r
def arrow(a,b,col=A):return Arrow(a,b,buff=.04,color=col,stroke_width=3,tip_length=.17)
def cards(s,strings,y=3.2,step=1.25):
 r=VGroup(*[box(z,0,y-i*step,7.65,.95,[C,A,G,P][i%4],35)for i,z in enumerate(strings)])
 s.play(LaggedStart(*[FadeIn(z,shift=UP*.15)for z in r],lag_ratio=.35),run_time=1.15);return r
def code(s,lines,y=1.4,size=32,w=7.75):
 rows=VGroup(*[T(i.lstrip(),size,C if i.strip().startswith('#') else FG,50,"DejaVu Sans Mono")for i in lines]).arrange(DOWN,aligned_edge=LEFT,buff=.15)
 unit=T("M",size,FG,50,"DejaVu Sans Mono").width*1.15
 for row,line in zip(rows,lines):row.shift(RIGHT*unit*(len(line)-len(line.lstrip())))
 if rows.width>w-.55:rows.scale_to_fit_width(w-.55)
 rows.move_to([0,y,0]);bg=RoundedRectangle(width=w,height=rows.height+.65,corner_radius=.16,stroke_color=E,fill_color=PN,fill_opacity=1).move_to(rows)
 s.play(FadeIn(bg),run_time=.22);s.play(LaggedStart(*[FadeIn(z,shift=RIGHT*.07)for z in rows],lag_ratio=.07),run_time=1.1);return VGroup(bg,rows)
def sequence(s,left,right,rows,y=3.1,step=1.2):
 l=VGroup(T(left,34,C,2.7).move_to([-3.0,4.25,0]),T(right,34,A,2.7).move_to([3.0,4.25,0]),DashedLine([-3.0,3.85,0],[-3,-2.5,0],color=E),DashedLine([3,3.85,0],[3,-2.5,0],color=E));s.add(l)
 for i,(z,d)in enumerate(rows):
  y1=y-i*step;a,b=([-3,y1,0],[3,y1,0])if d==1 else ([3,y1,0],[-3,y1,0]);ar=arrow(a,b,C if d==1 else A);lab=T(z,30,FG,5.85).move_to([0,y1+.35,0]);dot=Dot(a,color=C if d==1 else A,radius=.12);s.add(dot);s.play(GrowArrow(ar),dot.animate.move_to(b),FadeIn(lab),run_time=.55);s.remove(dot);l.add(ar,lab)
 return l
class EP094(Scene):
 def construct(self):
  h=head(self,"EP094 • ARGON2ID","¿Cómo guardar contraseñas","sin almacenar el texto?")
  p=box("P: contraseña ingresada",0,3.55,7.3,1,C,40);a=box("Argon2id + salt + parámetros",0,1.65,7.3,1.1,A,36);b=box("Base de datos: PHC",0,-.45,7.3,1.1,G,38)
  r=VGroup(p,a,b);self.add(p)
  for u,v in [(p,a),(a,b)]:
   ar=arrow(u.get_bottom(),v.get_top());d=Dot(u.get_bottom(),radius=.13,color=A);self.add(d);self.play(FadeIn(v),GrowArrow(ar),d.animate.move_to(v.get_top()),run_time=.58);self.remove(d);r.add(ar)
  z=labels(self,["No se conserva la contraseña en claro.","Hash de contraseña ≠ cifrado reversible.","No usar SHA-256 solo para almacenarla."],-3.65,35,A);self.wait(1.2)
  h=swap(self,h,VGroup(r,z),"Misma contraseña","salts diferentes")
  p=box("P: misma contraseña",0,3.65,6.8,.9,C,39);self.add(p);r=VGroup(p)
  for j,x in enumerate([-2.05,2.05],1):
   salt=box(f"Salt S{j} · 16 B",x,1.85,3.7,.9,A,34);tag=box(f"Tag h{j} · 32 B",x,-.35,3.7,.9,G,34);a1=arrow(p[0].get_bottom()+[x*.55,0,0],salt.get_top());a2=arrow(salt.get_bottom(),tag.get_top())
   self.play(GrowArrow(a1),FadeIn(salt),run_time=.45);self.play(GrowArrow(a2),FadeIn(tag),run_time=.45);r.add(salt,tag,a1,a2)
  z=labels(self,["h=Argon2id(P,S,m,t,p)","Salt aleatorio, público y distinto por registro.","Normalmente h₁≠h₂; reutilizar S al verificar."],-3.6,35);self.wait(1.45)
  h=swap(self,h,VGroup(r,z),"Argon2id hace costosa","la prueba de contraseñas")
  rs=VGroup()
  # Memory matrix illustrative of lanes, not exact addressing algorithm.
  for i in range(4):
   row=VGroup(*[Square(.49,stroke_width=2,color=C,fill_color=PN,fill_opacity=1).move_to([-2.6+j*.65,3.2-i*.69,0])for j in range(9)])
   rs.add(row);self.play(FadeIn(row),run_time=.3)
  for t in range(3):
   self.play(*[r.animate.set_fill([E,"#15636B","#1F7D73"][t],1)for r in rs],run_time=.37)
  z=labels(self,["m = 64 MiB = 65 536 KiB","t=3 pasadas; p=4 lanes.","Salt 16 B; tag 32 B.","RFC 9106: segunda opción recomendada.","Esquema de lanes; no bloques reales."],-3.4,37,A);self.wait(1.6)
  h=swap(self,h,VGroup(rs,z),"Registro en Python","cryptography ≥45")
  r=code(self,['from importlib import import_module', 'Argon2id = import_module(', ' "cryptography.hazmat.primitives"', ' ".kdf.argon2").Argon2id', 'from os import urandom', 'kdf = Argon2id(salt=urandom(16),', ' length=32, iterations=3, lanes=4,', ' memory_cost=65536)', 'phc = kdf.derive_phc_encoded(P)'],1.65,29)
  z=labels(self,["P son bytes de contraseña ya obtenidos.","Formato PHC: algoritmo, parámetros, salt, tag.","Ajustar costos según entorno y política."],-3.9,34);self.wait(1.4)
  h=swap(self,h,VGroup(r,z),"Verificar es repetir","con salt y costos guardados")
  r=code(self,['from importlib import import_module', 'InvalidKey = import_module(', ' "cryptography.exceptions").InvalidKey', 'try:', '    Argon2id.verify_phc_encoded(P, phc)', '    valido = True', 'except InvalidKey:', '    valido = False'],1.65,31)
  z=labels(self,["Aceptar o rechazar sin revelar detalles.","Limitar intentos; proteger registros.","No es garantía absoluta."],-3.9,36,A);self.wait(1.9)
class EP095(Scene):
 def construct(self):
  h=head(self,"EP095 • WEBAUTHN","¿Cómo autenticarte","sin enviar una contraseña?")
  top=box("Autenticador · par de claves",0,3.6,7.3,1,C,38);self.add(top);r=VGroup(top)
  for x,txt,col in [(-2,"Clave pública + ID",C),(2,"Clave privada",A)]:
   b=box(txt,x,1.25,3.7,1.1,col,35);ar=arrow(top.get_bottom()+[x*.5,0,0],b.get_top());self.play(GrowArrow(ar),FadeIn(b),run_time=.6);r.add(ar,b)
  z=labels(self,["Servidor registra la clave pública y el ID.","Privada gestionada por autenticador;","puede sincronizarse, nunca se envía al RP."],-3.5,36,A);self.wait(1.1)
  h=swap(self,h,VGroup(r,z),"Registro de credencial","vinculada al relying party")
  r=sequence(self,"Navegador","Servidor",[("Challenge y opciones",-1),("Respuesta de registro",1),("Credencial registrada",-1)],3.1,1.65)
  z=labels(self,["Verificar desafío, origin y rpIdHash.","Comprobar datos y política de registro."],-3.8,36);self.wait(1.5)
  h=swap(self,h,VGroup(r,z),"Autenticación","desafío nuevo y firma")
  r=sequence(self,"Cliente / auth.","Servidor",[("Challenge nuevo, un solo uso",-1),("A || SHA-256(C): firma del autenticador",1),("Resultado de autenticación",-1)],3.1,1.65)
  z=labels(self,["σ=Sign_sk(A || H(C))","A=authenticatorData; C=clientDataJSON.","H=SHA-256; servidor verifica con pk registrada."],-3.85,35,A);self.wait(1.55)
  h=swap(self,h,VGroup(r,z),"No alcanza la firma","hay que validar el contexto")
  r=VGroup()
  strings=["type = webauthn.get","challenge esperado y no consumido","origin esperado","rpIdHash = SHA-256(RP ID)","UP=1; UV=1 si se exige","BE/BS coherentes; credencial registrada","Firma válida y contador según política"]
  for i,txt in enumerate(strings):
   b=box(txt,0,3.9-i*.9,7.7,.77,C if i<4 else G,32);r.add(b);self.play(FadeIn(b,shift=RIGHT*.15),run_time=.32)
  z=labels(self,["Primitivas locales: 7 campos inválidos rechazados.","No es una ceremonia WebAuthn real."],-4.2,34);self.wait(1.6)
  h=swap(self,h,VGroup(r,z),"¿Por qué resiste phishing?","Vinculación al RP"
  )
  r=cards(self,["RP legítimo esperado: credencial aplicable","RP ajeno: credencial no aplicable","Navegador y autenticador limitan el ámbito"],3.45,1.25)
  z=labels(self,["OTP puede retransmitirse; passkey ligada al RP.","Resistencia ≠ inmunidad.","No elimina secuestro de sesión o dispositivo."],-3.5,35,A);self.wait(1.9)
class EP096(Scene):
 def construct(self):
  h=head(self,"EP096 • TLS 1.3","¿Cómo sabe HTTPS","que habla con el servidor?")
  r=cards(self,["https://ejemplo.test","Certificado X.509: identidad + clave pública","Firma del emisor + cadena confiada","TLS: confidencialidad e integridad AEAD"],3.65,1.25)
  z=labels(self,["Validar identidad del servicio y cadena.","Un certificado válido no garantiza","que la aplicación sea confiable."],-3.7,35,A);self.wait(1.25)
  h=swap(self,h,VGroup(r,z),"PKI: cadena de confianza","y nombre del servicio")
  r=VGroup()
  for i,txt in enumerate(["Ancla de confianza: fuera del canal","CA intermedia: firmada por superior","Certificado servidor: SAN + clave pública"]):
   b=box(txt,0,3.65-i*1.5,7.6,1.05,C if i!=2 else G,35);self.play(FadeIn(b),run_time=.35)
   if i>0:
    ar=arrow(r[-1].get_bottom(),b.get_top());self.play(GrowArrow(ar),run_time=.25);r.add(ar)
   r.add(b)
  z=labels(self,["Comprobar ruta, firmas y vigencia,","restricciones, política e identidad esperada.","El ancla no se confía por recibirla del servidor."],-3.7,35);self.wait(1.5)
  h=swap(self,h,VGroup(r,z),"ECDHE: las partes","acuerdan un secreto")
  r=sequence(self,"Cliente","Servidor",[("ClientHello: versiones, algoritmos, key_share",1),("ServerHello: parámetros, key_share",-1)],3.0,1.75)
  b1=box("ECDH(skC,pkS)",-2,-.5,3.7,.85,C,34);b2=box("ECDH(skS,pkC)",2,-.5,3.7,.85,A,34);self.play(FadeIn(b1),FadeIn(b2),run_time=.5);r.add(b1,b2)
  z=labels(self,["Z = ECDH(skC,pkS) = ECDH(skS,pkC)","Z no se transmite; HKDF deriva claves.","24 pares P-256: 32 bytes, prueba local."],-3.85,34,A);self.wait(1.6)
  h=swap(self,h,VGroup(r,z),"Handshake TLS 1.3","autenticar y finalizar")
  r=sequence(self,"Cliente","Servidor",[("ClientHello",1),("ServerHello",-1),("EncryptedExtensions, Certificate",-1),("CertificateVerify",-1),("Finished",-1),("Finished",1)],3.35,.9)
  z=labels(self,["Flujo ECDHE completo típico: sin PSK,","0-RTT, HRR ni autenticación del cliente.","Mensajes posteriores a ServerHello cifrados."],-4.5,34);self.wait(1.5)
  h=swap(self,h,VGroup(r,z),"Dos verificaciones","con funciones diferentes")
  r=cards(self,["CertificateVerify: firma con clave del certificado","64 espacios || contexto || 0x00 || hash transcript","Finished: HMAC(finished_key, hash transcript)","HKDF → claves de tráfico AEAD por dirección"],3.65,1.22)
  z=labels(self,["ECDHE acuerda; CertificateVerify autentica.","Finished confirma posesión de claves e integridad.","Primitivas locales; no handshake probado."],-4.35,34,A);self.wait(1.9)
