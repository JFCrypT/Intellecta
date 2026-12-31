import json,math
from pathlib import Path
p,q,e,d=13,19,17,89;n=p*q;phi=(p-1)*(q-1);assert n==247 and phi==216
assert sum(math.gcd(m,n)==1 for m in range(n))==phi and math.gcd(e,phi)==1 and (e*d)%phi==1 and 89*17-7*216==1
m=list(map(ord,'CRIPTO'));c=[pow(v,e,n)for v in m];assert c==[97,244,177,214,145,222] and [pow(v,d,n)for v in c]==m
assert all(pow(pow(m,e,n),d,n)==m for m in range(n))
assert [pow(67,k,n)for k in (1,2,4,8,16,17)]==[67,43,120,74,42,97]
assert [pow(97,k,n)for k in (1,2,4,8,16,32,64,89)]==[97,23,35,237,100,120,74,67]
fixed=[m for m in range(n)if pow(m,e,n)==m];assert len(fixed)==(1+math.gcd(e-1,p-1))*(1+math.gcd(e-1,q-1))==15 and {0,1,n-1}<=set(fixed)
r={'status':'PASS','course':'Clase 9 criptografía de clave pública; pp.6–9 definiciones, pp.11–15 generación, p.17 cifrado, p.19 descifrado, p.21 puntos fijos. Se preservan parámetros y CRIPTO; corregidas permutación de etiquetas, alcance de fórmula Euler y erratas de exponente/división.','sources':['Menezes, van Oorschot, Vanstone, Handbook of Applied Cryptography, §8.2, https://cacr.uwaterloo.ca/hac/about/chap8.pdf','IETF RFC 8017 §§3,5,7,8 https://www.rfc-editor.org/rfc/rfc8017.html','NIST DLMF §27.2–27.3 https://dlmf.nist.gov/27.2 https://dlmf.nist.gov/27.3','MIT 18.310 Coding for Secrecy https://math.mit.edu/~djk/18.310/Lecture-Notes/coding_for_secrecy_2007'],'checks':['count 216 coprime residues','ed=1 mod216, Bezout','all course ASCII c values','all 247 messages decrypt exactly including nonunits','square-and-multiply both directions','15 fixed points exhaustive and group count'],'fixed':fixed}
out=Path('output/MD11');out.mkdir(parents=True,exist_ok=True);(out/'QA_TEORICA.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print('PASS',len(r['checks']))
