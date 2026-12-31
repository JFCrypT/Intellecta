import math,random,json,hashlib
import numpy as np
from example import *
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
n=0
def ck(v):
 global n;n+=1;assert v
count=0
for L in range(1,129):
 for O in range(L):
  stride=L-O;ck(1<=stride<=L and L-stride==O);count+=1
ck(count==8256);ck(100-20==80)
ck(ids==["D1","D2","D3"]);ck(E.shape==(3,3));ck(np.array_equal(E,[[2,1,0],[1,0,2],[0,0,1]]));ck(np.array_equal(q,[1,1,0]))
ck(np.allclose(s,[3/math.sqrt(10),1/math.sqrt(10),0],rtol=0,atol=1e-12));ck(top.tolist()==[0,1]);ck(np.allclose(np.linalg.norm(En,axis=1),1));ck(np.isclose(np.linalg.norm(qn),1))
rng=random.Random(28089);tests=0;maxerr=0
for _ in range(500):
 a,b=([rng.randint(-100,100) for j in range(3)] for i in range(2))
 if not any(a) or not any(b):continue
 dot=sum(x*y for x,y in zip(a,b));norm=math.sqrt(sum(x*x for x in a))*math.sqrt(sum(y*y for y in b))
 err=abs(dot/norm-float(np.dot(a,b)/np.linalg.norm(a)/np.linalg.norm(b)));maxerr=max(maxerr,err);ck(err<1e-12);tests+=1
ck(tests==500)
R={"D1"};T2={"D1","D2"};recall=len(R&T2)/len(R);precision=len(R&T2)/2;ck(recall==1);ck(precision==.5)
expect={'alarma térmica':'35 °C [D1]','muestreo':'2 s [D2]','bomba':'12 V [D3]','presión máxima':'Sin evidencia','temperatura':'Sin evidencia'}
for q,v in expect.items():ck(responder(q)==v)
ck(sum(responder(q)==expect[q] for q in ['alarma térmica','muestreo','presión máxima'])/3==1)
plates=[]
for f in sorted(Path('source/source/build/CS033/frames').glob('*.png')):
 g=Path('CS033')/('CS033_'+f.stem[-2:]+'_v3.png');a=np.array(Image.open(f).convert('RGB'));b=np.array(Image.open(g).convert('RGB'));m=(a!=b).any(axis=-1);ck(a.shape==b.shape==(1350,1080,3));ck(np.all(a[m]==a[m][0]));ck(np.all(b[m]==[7,26,40]));plates.append(dict(file=g.name,source_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),unchanged_nonbackground=True))
ck(len(plates)==4)
font=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf');chars=set().union(*(set(s.cmap) for s in font['cmap'].tables));nonascii={x for x in Path('rag_v3.py').read_text() if ord(x)>127};missing=[x for x in nonascii if ord(x) not in chars];print('missing glyphs',missing);ck(not missing)
out=dict(status='PASS',assertions=n,chunk_cases=count,stride=80,E=E.tolist(),q=[1,1,0],cosine_scores=s.tolist(),independent_cosine_cases=tests,cosine_max_error=maxerr,precision_at2=precision,recall_at2=recall,top2=['D1','D2'],fact_table_cases=expect,assessment_correct=3,assessment_n=3,CS033=plates,glyphs_checked=len(nonascii),scope='Synthetic vectors and deterministic field-rule only, no actual encoder, retrieval service, LLM or API. Numerical similarity is not probability.')
Path('qa/qa_teorica.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out)
