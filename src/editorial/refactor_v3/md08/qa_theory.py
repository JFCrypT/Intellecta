"""Exact-integer and provenance verification."""
from pathlib import Path
from fractions import Fraction
from itertools import product
from math import gcd
import hashlib,json,sympy as S
from fontTools.ttLib import TTFont
p=Path(__file__).resolve().parent;root=p.parents[2]
pdf=root/'Clase 6 - Ecuaciones diofánticas(2).pdf';zipf=root/'Intellecta_MD08_v1.1_checkpoint.zip'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='63435bb52c9fa9986d4f48052283ea908b985ddd95eb633959cedd79319c67f2'
assert hashlib.sha256(zipf.read_bytes()).hexdigest()=='4017695c0d03b914e849ac258c2438b2a8599ebe767004990805253ce7616204'
cases=[(2,3,6,[(0,2),(3,0),(-3,4)]),(4,6,5,[]),(84,60,12,[(-2,3),(3,-4),(-7,10)]),(84,60,36,[(-6,9)]),(15,10,65,[(1,5),(3,2)]),(2,-5,1,[(3,1),(-2,-1),(13,5),(8,3)]),(6,-9,-30,[(10,10),(40,30),(-20,-10)]),(6,-9,8,[]),(45,75,40,[]),(45,75,-40,[]),(45,75,90,[(-3,3),(2,0)]),(42,105,30,[]),(44,-121,1540,[(-20,-20)]),(1820,231,7,[(8,-63)]),(5400,97,1,[(3,-167)]),(5400,97,2,[(6,-334)]),(3402,114,6,[(6,-179)]),(-3402,114,6,[(-6,-179)]),(3402,114,30,[(30,-895)]),(-2,5,11,[(22,11)]),(4,10,36,[(-36,18)])]
results=[]
for a,b,c,ex in cases:
 d=gcd(a,b);possible=c%d==0;assert possible==bool(ex)
 assert all(a*x+b*y==c for x,y in ex);results.append({'a':a,'b':b,'c':c,'gcd':d,'solvable':possible,'examples':ex})
def trace(a,b):
 r0,r1=a,b;x0,y0,x1,y1=1,0,0,1;R=[(r0,x0,y0,None),(r1,x1,y1,None)]
 while r1:
  q,r=divmod(r0,r1);assert 0<=r<r1;x,y=x0-q*x1,y0-q*y1;assert r==a*x+b*y
  R.append((r,x,y,q));r0,r1=r1,r;x0,x1=x1,x;y0,y1=y1,y
 assert r0==gcd(a,b) and a*x0+b*y0==r0;xx,yy,d=S.gcdex(a,b);assert d==r0 and a*xx+b*yy==d;return R
traces={f'{a},{b}':trace(a,b)for a,b in[(84,60),(1820,231),(5400,97),(3402,114)]}
for ab,val in [('84,60',(12,-2,3)),('1820,231',(7,8,-63)),('5400,97',(1,3,-167)),('3402,114',(6,6,-179))]:assert traces[ab][-2][:3]==val
latt=[(2,3,6,-5,5,-3,5),(2,-5,1,-5,15,-3,7),(4,6,5,-5,5,-3,5),(84,60,12,-8,5,-5,11),(-2,5,11,10,32,5,16),(3,2,13,-2,6,-3,9)]
points=[]
for a,b,c,x0,x1,y0,y1 in latt:points.append({'example':[a,b,c],'points':[(x,y)for x in range(x0,x1+1)for y in range(y0,y1+1)if a*x+b*y==c]})
assert not points[2]['points'];assert points[-1]['points']==[(-1,8),(1,5),(3,2),(5,-1)];assert [(x,y)for x,y in points[-1]['points']if x>=0 and y>=0]==[(1,5),(3,2)]
assert [(x,y)for x in range(65//15+1)for y in range(65//10+1)if 15*x+10*y==65]==[(1,5),(3,2)]
nf,np=0,0
for a,b in product(range(-6,7),repeat=2):
 if not(a or b):continue
 u,v,d=map(int,S.gcdex(a,b));assert d==gcd(a,b) and a*u+b*v==d
 for c in range(-9,10):
  real={(x,y)for x in range(-8,9)for y in range(-8,9)if a*x+b*y==c}
  if c%d:assert not real
  else:
   x0,y0=u*(c//d),v*(c//d);sx,sy=b//d,-a//d
   for x,y in real:
    k=Fraction(x-x0,sx)if sx else Fraction(y-y0,sy)
    assert k.denominator==1 and x==x0+sx*k and y==y0+sy*k
   for k in range(-12,13):assert a*(x0+sx*k)+b*(y0+sy*k)==c
   nf+=1;np+=len(real)
cm=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf').getBestCmap();missing={n:sorted({c for c in(p/n).read_text()if ord(c)>127 and ord(c)not in cm})for n in('md08_v3.py','cs044.py')};assert not any(missing.values()),missing
out={'status':'PASS','course_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'checkpoint_sha256':hashlib.sha256(zipf.read_bytes()).hexdigest(),'examples':results,'euclid_exact_traces':traces,'lattice_points':points,'family_cases':nf,'family_grid_points_inverse_verified':np,'applied_pairs':[(1,5),(3,2)],'font_missing':missing}
(p/'qa_theory.json').write_text(json.dumps(out,indent=2));print('PASS',nf,np)
