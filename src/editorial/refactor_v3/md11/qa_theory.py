from pathlib import Path
from math import gcd,lcm
import hashlib,json,ast
from itertools import product
from fontTools.ttLib import TTFont
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature
p=Path(__file__).resolve().parent;root=p.parents[2];pdf=root/'Clase 9 - Criptografía de clave pública(1).pdf';zipf=root/'Intellecta_MD11_v1.1_checkpoint.zip'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='761a95a5beddc0f808f61b2868480eb6c21e05c7ee4772a42d7a6836726907c0'
assert hashlib.sha256(zipf.read_bytes()).hexdigest()=='6ff2bf2609ed9a5172a3344a29ea4558c45cbd97ad4a7016538c684fc606e690'
P,Q,N,E,D,PHI=13,19,247,17,89,216;MSG='CRIPTO';assert P*Q==N and P!=Q
assert all(all(k%d for d in range(2,int(k**.5)+1)) for k in (P,Q))
assert PHI==(P-1)*(Q-1)==sum(gcd(m,N)==1 for m in range(N))
assert gcd(E,PHI)==1 and E*D==1+7*PHI and E*D%lcm(P-1,Q-1)==1
assert D==pow(E,-1,PHI);assert pow(41,-1,216)==137
# Independent modular multiplication, not Python pow.
def repeated(a,e,n):
 r=1
 for _ in range(e):r=r*a%n
 return r
def sqr(a,e,n):
 rows=[];v=a%n;k=1;acc=1
 while k<=e:
  rows.append((k,v,bool(e&k)))
  if e&k:acc=acc*v%n
  v=v*v%n;k*=2
 return rows,acc
def extended(a,b):
 R=[(a,1,0,None),(b,0,1,None)]
 while R[-1][0]:
  r0,x0,y0,_=R[-2];r1,x1,y1,_=R[-1];q,r=divmod(r0,r1);x,y=x0-q*x1,y0-q*y1;assert a*x+b*y==r;R.append((r,x,y,q))
 return R
trace=extended(PHI,E);assert trace[-2][:3]==(1,-7,89)
M=list(map(ord,MSG));C=[repeated(m,E,N)for m in M];assert C==[97,244,177,214,145,222]
assert [repeated(c,D,N)for c in C]==M
for m in range(N):
 c=repeated(m,E,N);assert c==pow(m,E,N)==sqr(m,E,N)[1]
 out=repeated(c,D,N);assert out==m==sqr(c,D,N)[1]
 assert repeated(m,E*D,P)==m%P and repeated(m,E*D,Q)==m%Q
fix=[m for m in range(N)if repeated(m,E,N)==m]
assert fix==[0,1,18,38,39,57,77,96,151,170,190,208,209,229,246]
fp=[m for m in range(P)if repeated(m,E,P)==m];fq=[m for m in range(Q)if repeated(m,E,Q)==m]
assert fp==[0,1,5,8,12] and fq==[0,1,18]
crt={f'{x},{y}':next(m for m in range(N)if m%P==x and m%Q==y)for x,y in product(fp,fq)}
assert sorted(crt.values())==fix and len(fix)==(1+gcd(E-1,P-1))*(1+gcd(E-1,Q-1))==15
assert sum(gcd(m,N)!=1 for m in range(N))==31
assert sqr(67,17,N)[1]==97 and sqr(97,89,N)[1]==67
# Independently exercise operational schemes with a real-size ephemeral key.
key=rsa.generate_private_key(public_exponent=65537,key_size=2048);oaep=padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None);m=b'Intellecta RSA QA';ct1=key.public_key().encrypt(m,oaep);ct2=key.public_key().encrypt(m,oaep);assert ct1!=ct2 and key.decrypt(ct1,oaep)==key.decrypt(ct2,oaep)==m
# SHA-256 OAEP needs k >= 2hLen+2 even for empty message; 247 has k=1.
assert (N.bit_length()+7)//8 <2*32+2
pss=padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=32);sig=key.sign(m,pss,hashes.SHA256());key.public_key().verify(sig,m,pss,hashes.SHA256())
try:key.public_key().verify(sig,m+b'!',pss,hashes.SHA256());raise AssertionError('alteration accepted')
except InvalidSignature:pass
cm=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf').getBestCmap();missing={n:sorted({c for c in(p/n).read_text()if ord(c)>127 and ord(c)not in cm})for n in ('md11_v3.py','cs047.py')};assert not any(missing.values()),missing
out={'status':'PASS','source_pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'checkpoint_sha256':hashlib.sha256(zipf.read_bytes()).hexdigest(),'p_q_n_e_d_phi':[P,Q,N,E,D,PHI],'lambda':lcm(P-1,Q-1),'ee_trace':trace,'e41_inverse':137,'ASCII':M,'cipher':C,'all_247_roundtrips_and_prime_proof':True,'pow_square_and_multiply_crosscheck_all_247':True,'square_encrypt_67_17':sqr(67,17,N)[0],'square_decrypt_97_89':sqr(97,89,N)[0],'fixed_points':fix,'fixed_mod_13':fp,'fixed_mod_19':fq,'CRT_pairs':crt,'RSAES_OAEP_two_ciphertexts_roundtrip':True,'RSASSA_PSS_verify_and_reject_modified_message':True,'toy_OAEP_impossible_size':True,'font_missing':missing}
(p/'qa_theory.json').write_text(json.dumps(out,indent=2));print('PASS all 247, 15 fixed, OAEP and PSS')
