from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9CB8C6';E='#315568';PN='#102B3B';G='#9DEB75'
def f(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def tx(s,x,y,n=37,col=W,b=False,w=960):
 font=f(n,b)
 while d.textlength(s,font=font)>w:n-=1;font=f(n,b)
 d.text((x,y),s,font=font,fill=col)
def card(y,h,title,lines):
 d.rounded_rectangle((60,y,1020,y+h),radius=18,fill=PN,outline=E,width=2);tx(title,86,y+20,42,C,True,900)
 for i,l in enumerate(lines):tx(l,86,y+82+i*52,36,W,False,900)
def start(n,title,sub):
 global im,d
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx('INTELLECTA',60,35,26,M,True);tx('AUTENTICACIÓN · CS035',620,35,26,M)
 tx(title,60,100,59,W,True);tx(sub,60,185,37,C);d.line((60,245,1020,245),fill=E,width=3)
 tx('CRIPTOGRAFÍA EN INTERNET',60,1290,26,M,True);tx(f'{n}/4',955,1290,26,M)
def end(n):Path('CS035').mkdir(exist_ok=True);im.save(f'CS035/CS035_{n:02}.png',optimize=True)
start(1,'Contraseñas: Argon2id','Derivación lenta, no cifrado reversible')
card(270,260,'Registrar',['h=Argon2id(P,S,m,t,p).','Salt aleatorio 16 B, público y único por registro.','Guardar parámetros, salt y tag en PHC.'])
card(550,260,'Costos RFC 9106',['m=64 MiB, t=3, p=4; tag 32 bytes.','Segunda recomendación, según recursos.','Ajustar costos a entorno y política.'])
card(830,300,'Verificar',['Argon2id.verify_phc_encoded(P, phc).','Reutilizar mismo salt y parámetros guardados.','Aceptar o rechazar sin revelar detalles.'])
tx('No guardar P ni usar hash rápido solo.',65,1175,37,A,True);end(1)
start(2,'Passkeys / WebAuthn','Registrar y autenticar con clave pública')
card(270,250,'Registro',['Servidor guarda ID y clave pública; privada no se','transmite al RP (puede sincronizarse).'])
card(540,250,'Aserción',['σ=Sign_sk(A || H(C)); H=SHA-256.','A=authenticatorData; C=clientDataJSON.','Challenge nuevo y de un solo uso.'])
card(810,325,'Validación',['Tipo, challenge, origin y rpIdHash.','UP=1; UV=1 si se exige; BE/BS coherentes.','Firma y credencial registrada; contador según riesgo.'])
tx('Resiste phishing por vinculación al RP, no inmunidad.',65,1185,34,A,True);end(2)
start(3,'PKI y certificados X.509','Identidad y cadena de confianza')
card(270,260,'Certificado',['Identidad, clave pública, vigencia y extensiones.','Firma del emisor.'])
card(550,260,'Cadena',['Ancla confiada → CA intermedia → servidor.','Verificar restricciones, política, firmas y vigencia.'])
card(830,300,'Identidad del servicio',['Comparar nombre DNS esperado con SAN.','Ancla de confianza verificada fuera del canal.'])
tx('Certificado válido no hace confiable la aplicación.',65,1175,34,A,True);end(3)
start(4,'TLS 1.3: handshake','Flujo completo típico ECDHE')
card(270,260,'Acuerdo',['Z=ECDH(skC,pkS)=ECDH(skS,pkC).','ClientHello/ServerHello: intercambio público.','Z no se transmite; HKDF deriva material.'])
card(550,260,'Autenticación y verificación',['EncryptedExtensions, Certificate; cifrados.','CertificateVerify: firma contexto + hash transcript.','Finished: HMAC(finished_key, hash transcript).'])
card(830,300,'Datos',['Finished cliente, después AEAD de aplicación.','Claves de tráfico por dirección; clave cert. distinta.','Sin PSK, 0-RTT, HRR ni autenticación del cliente.'])
tx('RFC 9846; funciones distintas, no seguridad absoluta.',65,1175,34,A,True);end(4)
