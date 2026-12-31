from model import *
from itertools import product
import json
checks=[]
def ck(n,t,d):
 assert t,(n,d);checks.append({'test':n,'status':'PASS','detail':d})
ck('Exact alphabet class p37',len(AL)==27 and AL[14]=='Ñ' and AL[15]=='O' and AL[-1]=='Z',AL)
ck('Class Caesar CALCO k16',caesar('CALCO',16)=='RPARE' and caesar('RPARE',-16)=='CALCO',[caesar('CALCO',16),caesar('RPARE',-16)])
ck('Class individual Caesar residues',[(AL.index(a),AL.index(b))for a,b in zip('CALCO','RPARE')]==[(2,18),(0,16),(11,0),(2,18),(15,4)],[(AL.index(a),AL.index(b))for a,b in zip('CALCO','RPARE')])
ck('Dossier Caesar HOLA k3',caesar('HOLA',3)=='KRÑD' and caesar('KRÑD',-3)=='HOLA',caesar('HOLA',3))
ck('Dossier Caesar HOLA k1',caesar('HOLA',1)=='IPMB',caesar('HOLA',1))
ck('Wrap Z k3',(26+3)%27==2 and caesar('Z',3)=='C',caesar('Z',3))
ck('Class uses 27, Sage default 26 differs',''.join('ABCDEFGHIJKLMNOPQRSTUVWXYZ'[('ABCDEFGHIJKLMNOPQRSTUVWXYZ'.index(c)+16)%26]for c in 'CALCO')=='SQBSE','CALCO→SQBSE in A–Z; CALCO→RPARE in A–Z+Ñ')
maps=[]
for k in range(27):
 e=caesar(AL,k);assert len(set(e))==27 and caesar(e,-k)==AL
 maps.append(e)
ck('All 27 Caesar mappings are permutations and reversibility',len(set(maps))==27,{'keys':27,'symbols_per_key':27,'tested':729})
ck('Vigenere exact class key',repeatkey('DOS',5)=='DOSDO',repeatkey('DOS',5))
ck('Vigenere exact class CALCO DOS',vig('CALCO','DOS')=='FODFD'and vig('FODFD','DOS',True)=='CALCO',vig('CALCO','DOS'))
ck('Vigenere class residues',[(AL.index(m),AL.index(k),AL.index(c))for m,k,c in zip('CALCO','DOSDO','FODFD')]==[(2,3,5),(0,15,15),(11,19,3),(2,3,5),(15,15,3)],[(AL.index(m),AL.index(k),AL.index(c))for m,k,c in zip('CALCO','DOSDO','FODFD')])
ck('Dossier Vigenere HOLA SOLS',repeatkey('SOL',4)=='SOLS'and vig('HOLA','SOL')=='ZDVS'and vig('ZDVS','SOL',True)=='HOLA',vig('HOLA','SOL'))
cnt=0
for a,b in product(AL,repeat=2):
 c=vig(a,b);assert AL.index(c)==(AL.index(a)+AL.index(b))%27 and vig(c,b,True)==a;cnt+=1
ck('All single-letter Vigenere modular additions and inverse',cnt==729,cnt)
cnt=0
for a,b in product(AL,repeat=2):
 m=a+b+'Ñ';k=b+a
 assert vig(vig(m,k),k,True)==m;cnt+=1
ck('Vigenere two-letter periodic keys exercise',cnt==729,cnt)
ck('Period SOL repeated',repeatkey('SOL',9)=='SOLSOLSOL' and all(repeatkey('SOL',9)[i]==repeatkey('SOL',9)[i+3]for i in range(6)),'SOLSOLSOL')
try:repeatkey('',2);ok=False
except ValueError:ok=True
ck('Reject empty key',ok,'must nonempty')
ck('Exact class Polybius square 25 cells',len(PGRID)==5 and all(len(r)==5 for r in PGRID)and len(set(PENC.values()))==25,PGRID)
ck('I/J ambiguity only',PENC['I']==PENC['J']=='24' and len(PENC)==26 and 'Ñ'not in PENC,{'24':PDEC['24'],'codes':len(set(PENC.values()))})
for row in range(1,6):
 for col in range(1,6):
  pair=str(row)+str(col);v=PDEC[pair];assert all(PENC[c]==pair for c in v.split('/'))
ck('All 25 Polybius cell pairs valid',len(PDEC)==25,dict(PDEC))
full=poly('SE ACERCA EL ENEMIGO')
ck('Exact p49 Polybius message',' '.join(''.join(w)for w in full)=='4315 111315421311 1531 15331532242234',full)
ck('Dossier HOLA Polybius encode/decode',poly('HOLA')==[['23','34','31','11']]and polydec([['23','34','31','11']])==['HOLA'],poly('HOLA'))
ck('p49 ambiguity not hidden',polydec(full)==['SE','ACERCA','EL','ENEMI/JGO'],polydec(full))
print(json.dumps({'status':'PASS','count':len(checks),'checks':checks},ensure_ascii=False,indent=2))
