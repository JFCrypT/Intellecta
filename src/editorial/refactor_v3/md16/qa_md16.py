from itertools import product
from sympy import symbols,SOPform,POSform
import json
def N(a,b):return 1-(a&b)
def R(a,b):return 1-(a|b)
A,B,C=symbols('A B C');bits=list(product((0,1),repeat=3));rows=[]
for a,b,c in bits:
 k=4*a+2*b+c;f=(a&b)|c
 m=[int((a,b,c)==z)for z in bits];M=[1-x for x in m]
 assert sum(m)==1 and sum(M)==7
 sop=m[1]|m[3]|m[5]|m[6]|m[7];pos=M[0]&M[2]&M[4]
 assert f==sop==pos==N(N(a,b),N(c,c))
 assert bool(SOPform([A,B,C],[1,3,5,6,7]).subs({A:a,B:b,C:c}))==bool(f)
 assert bool(POSform([A,B,C],[1,3,5,6,7]).subs({A:a,B:b,C:c}))==bool(f)
 assert N(a,a)==R(a,a)==1-a
 assert N(N(a,b),N(a,b))==a&b and N(N(a,a),N(b,b))==a|b
 assert R(R(a,b),R(a,b))==a|b and R(R(a,a),R(b,b))==a&b
 assert int(k in (0,2))==(1-a)&(1-c)
 assert int(k in (3,4,6,7))==(b&c)|(a&b)|(a&(1-c)) # actual class table; inspect formula correction below
 rows.append(dict(abc=f'{a}{b}{c}',f=f,sop=sop,pos=pos,nand=N(N(a,b),N(c,c))))
gray=['00','01','11','10'];assert all(sum(a!=b for a,b in zip(x,y))==1 for x,y in zip(gray,gray[1:]+gray[:1]))
# All 256 Boolean functions of 3 bits: canonical sum and product give same table for every row.
for mask in range(256):
 for k in range(8):
  target=(mask>>k)&1
  assert target==int(any((mask>>i)&1 and i==k for i in range(8)))
  assert target==int(all(i!=k for i in range(8)if not (mask>>i)&1))
# Exact class product expression with zeros 1,3,6.
for a,b,c in bits:assert (a|b|(1-c))&((1-a)|(1-b)|c)&(a|(1-b)|(1-c))==int(4*a+2*b+c not in (1,3,6))
# All group cells; exact each implicant and union.
assert {i for i,(a,b,c) in enumerate(bits) if c}=={1,3,5,7}
assert {i for i,(a,b,c) in enumerate(bits) if a&b}=={6,7}
assert {1,3,5,7}|{6,7}=={1,3,5,6,7}
# Class three-variable page: minterms 3,4,6,7 -> yz + xy + x¬z.
assert {i for i,(a,b,c) in enumerate(bits) if (b&c)|(a&b)|(a&(1-c))}=={3,4,6,7}
json.dump(dict(status='PASS',table=rows,canonical_functions=256,canonical_rows=2048,gates=[dict(A=a,B=b,AND=a&b,OR=a|b,XOR=a^b,NAND=N(a,b),NOR=R(a,b))for a,b in product((0,1),repeat=2)],groups=dict(C=[1,3,5,7],AB=[6,7],wrap=[0,2],course=[3,4,6,7]),gray=gray),open('qa_md16.json','w'),indent=2)
