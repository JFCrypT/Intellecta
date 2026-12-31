import json,math,itertools
from pathlib import Path
from sympy import Poly,symbols
assert 0xBECA^0xFE12==0x40D8 and 0x40D8^0xFE12==0xBECA
assert all(sorted(m^k for k in range(4))==list(range(4))for m in range(4))
assert (0b1011^0b1100)^(0b0110^0b1100)==0b1101
state=(0,1,1,0);ss=[];seq=[]
while state not in ss:ss.append(state);seq.append(state[-1]);state=(state[0]^state[-1],*state[:3])
assert len(ss)==15 and state==(0,1,1,0) and all(any(x)for x in ss)
assert ''.join(map(str,seq))=='011001000111101' and seq.count(1)==8 and seq.count(0)==7
runs=[len(list(g))for _,g in itertools.groupby(seq)];assert seq[0]!=seq[-1] and sorted(runs)==[1,1,1,1,2,2,3,4]
ac=[sum(1 if seq[i]==seq[(i+t)%15] else -1 for i in range(15))for t in range(15)];assert ac==[15]+[-1]*14
x=symbols('x');assert Poly(x**4+x+1,x,modulus=2).is_irreducible
q={'status':'PASS','course':'Clase 10 Criptografía de clave privada: bloque/flujo, Vernam y ejemplos BECA/FE12, LFSR <4,1+D+D⁴>, semilla 0110, período 15 y Golomb. Se corrige la caracterización del cifrado de flujo y conteo de ceros/unos del ejemplo.','sources':['NIST FIPS 197 https://csrc.nist.gov/pubs/fips/197/final','NIST SP 800-38A https://csrc.nist.gov/pubs/sp/800/38/a/final','IETF RFC 8439 https://www.rfc-editor.org/rfc/rfc8439.html','Shannon (1949) Communication Theory of Secrecy Systems https://doi.org/10.1002/j.1538-7305.1949.tb00928.x','Menezes, van Oorschot, Vanstone HAC §6.2 https://cacr.uwaterloo.ca/hac/about/chap6.pdf'],'checks':['Vernam example forward/back','exhaustive uniform ciphertext distribution for 2 bits','reuse XOR identity','15 distinct nonzero states','exact cycle output and balance','cyclic run lengths','all 15 autocorrelation shifts','irreducibility and max period establish primitivity in convention'],'states':[''.join(map(str,t))for t in ss],'sequence':seq,'autocorrelation':ac}
p=Path('output/MD12');p.mkdir(parents=True,exist_ok=True);(p/'QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
