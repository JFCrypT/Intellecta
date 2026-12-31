from itertools import product
from sympy import symbols,SOPform,POSform
from pathlib import Path
import json
A,B,C=symbols('A B C');mins=[1,3,5,6,7];zeros=[0,2,4]
nand=lambda a,b:1-(a&b);nor=lambda a,b:1-(a|b)
for a,b,c in product((0,1),repeat=3):
 f=(a&b)|c;k=4*a+2*b+c
 assert f==int(k in mins)==int(k not in zeros)
 assert f==((1-a)&(1-b)&c)|((1-a)&b&c)|(a&(1-b)&c)|(a&b&(1-c))|(a&b&c)
 assert f==(a|b|c)&(a|(1-b)|c)&((1-a)|b|c)
 assert nand(nand(a,b),nand(c,c))==f
 assert nand(a,a)==nor(a,a)==1-a
 assert nand(nand(a,b),nand(a,b))==a&b
 assert nand(nand(a,a),nand(b,b))==a|b
 assert nor(nor(a,b),nor(a,b))==a|b
 assert nor(nor(a,a),nor(b,b))==a&b
 assert int(k in (0,2))==(1-a)&(1-c)
 assert bool(SOPform([A,B,C],mins).subs({A:a,B:b,C:c}))==bool(f)
 assert bool(POSform([A,B,C],mins).subs({A:a,B:b,C:c}))==bool(f)
assert all(sum(a!=b for a,b in zip(x,y))==1 for x,y in zip(['00','01','11','10'],['01','11','10','00']))
q={'status':'PASS','course':'Clase 10 Funciones booleanas y circuitos lógicos: formas normales y completitud funcional NAND/NOR. Corrección: FNC es PRODUCTO de disyunciones. Karnaugh como extensión verificada con MIT.','sources':['MIT 6.004 Combinational logic worksheet https://live.ocw.mit.edu/courses/6-004-computation-structures-spring-2017/a6ebd5243315913900601c535cdb7a52_combinational_worksheet.pdf#page=1','MIT 6.111 Combinational logic (Karnaugh, gates) https://ocw.mit.edu/courses/6-111-introductory-digital-systems-laboratory-spring-2006/340fab3bd54502c96ef177100c99b0f8_l2_combi_logic.pdf#page=9'],'checks':['SOP canonical','POS canonical','NAND network','NAND NOT AND OR','NOR NOT OR AND','edge-wrap function','CAS SOP equivalence','CAS POS equivalence','Gray cycle including wrap']}
p=Path('output/MD16');p.mkdir(parents=True,exist_ok=True);(p/'QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
