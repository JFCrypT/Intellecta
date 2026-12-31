from model import *
from pathlib import Path
import json
checks={}
def check(k,b):assert b,k;checks[k]='PASS'
# exact traces
check('class CON 111101',dtrace(CON,'q0','111101')==['q0','q0','q0','q0','q0','q1','q2'])
check('class CON 111110',dtrace(CON,'q0','111110')[-1]=='q1')
check('class ODD ABAAB',dtrace(ODD,'q0','ABAAB')[-1]=='q1')
check('class even-even original AABBAA',dtrace(EVEN2,'q0','AABBAA')==['q0','q3','q0','q1','q0','q3','q0'])
check('prior parity accepted',dtrace(P,'P','101')==['P','I','I','P'])
check('prior parity rejected',dtrace(P,'P','1011')==['P','I','I','P','I'])
check('class AFN ABBA',ntrace(NBA,{'q0'},'ABBA')==[{'q0'},{'q0'},{'q0','q1'},{'q0','q1'},{'q0','q2'}])
check('class AFN BBABAB',ntrace(NBA,{'q0'},'BBABAB')==[{'q0'},{'q0','q1'},{'q0','q1'},{'q0','q2'},{'q0','q1'},{'q0','q2'},{'q0','q1'}])
check('prior AFN 1001',ntrace(N01,{'q0'},'1001')[-1]=={'q0','q2'})
check('prior AFN 1000',ntrace(N01,{'q0'},'1000')[-1]=={'q0','q1'})
S,D=subset(N01,'01',{'q0'})
check('subset table exact',S==[frozenset({'q0'}),frozenset({'q0','q1'}),frozenset({'q0','q2'})] and [[D[s][a]for a in '01']for s in S]==[[S[1],S[0]],[S[1],S[2]],[S[1],S[0]]])
count=0
for w in words('01',10):
 assert (dtrace(P,'P',w)[-1]=='P')==(w.count('1')%2==0)
 assert (dtrace(CON,'q0',w)[-1]=='q2')==('01'in w)
 assert ('q2'in ntrace(N01,{'q0'},w)[-1])==w.endswith('01')
 assert ('q2'in dtrace(D,S[0],w)[-1])==w.endswith('01')
 out=[INVOUT[q]for q in dtrace(INV,'q0',w)]
 assert out[1:]==[1-int(a)for a in w] and out[0]==0
 outp=[POUT[q]for q in dtrace(P,'P',w)]
 assert outp==[w[:n].count('1')%2 for n in range(len(w)+1)]
 count+=6
check('exhaustive binary tests '+str(count),True)
count=0
for w in words('AB',10):
 assert (dtrace(ODD,'q0',w)[-1]=='q1')==(w.count('A')%2==1)
 assert (dtrace(EVEN2,'q0',w)[-1]=='q0')==(w.count('A')%2==0 and w.count('B')%2==0)
 assert ('q2'in ntrace(NBA,{'q0'},w)[-1])==w.endswith('BA')
 assert ntrace(NBA,{'q0'},w)==ntrace(N01,{'q0'},w.translate(str.maketrans('AB','10')))
 count+=4
check('exhaustive class alphabet tests '+str(count),True)
check('class inversion', ''.join(str(INVOUT[q])for q in dtrace(INV,'q0','0010111'))=='01101000')
check('prior parity outputs', ''.join(str(POUT[q])for q in dtrace(P,'P','1011'))=='01101')
p=Path(__file__).parent.parent;p.joinpath('QA_checks.json').write_text(json.dumps(checks,indent=2,ensure_ascii=False));print(len(checks),'PASS')
