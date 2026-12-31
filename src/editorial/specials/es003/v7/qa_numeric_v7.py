from toy_llm_v7 import *
from pathlib import Path
from fontTools.ttLib import TTFont
import math,json,hashlib
n=0
def ck(a):
 global n;n+=1;assert a
# Dimensions and explicit remapping, exact original example IDs recorded separately.
ck(''.join(TOKENS[:4])=='¿Tomamos café?');ck(DISPLAY_IDS[:4]==[17,8,23,5]);ck(len(TOKENS)==6 and len(E)==6 and WOUT.shape==(2,6))
d=D;ck(np.allclose(d['X'],[[1,0],[0,1],[1,1],[1,0]]));ck(d['Q'].shape==d['K'].shape==d['V'].shape==(4,2))
# Independent scalar implementation of dot scores, stable masked normalization and weighted values.
A=np.zeros((4,4));O=np.zeros((4,2))
for i in range(4):
 scores=[sum(d['Q'][i,k]*d['K'][j,k] for k in range(2))/math.sqrt(2) for j in range(i+1)]
 weights=[math.exp(x-max(scores)) for x in scores];den=sum(weights)
 for j in range(i+1):
  A[i,j]=weights[j]/den
  for k in range(2):O[i,k]+=A[i,j]*d['V'][j,k]
 ck(abs(A[i].sum()-1)<1e-12);ck(np.all(A[i,i+1:]==0));ck(np.all(np.isneginf(d['M'][i,i+1:])))
ck(np.allclose(A,d['A'],atol=1e-14));ck(np.allclose(O,d['O'],atol=1e-14))
# Verify prefix-invariance to added fifth token, including logits (causality).
next_id=int(np.argmax(d['probs']));d5=compute([0,1,2,3,next_id]);ck(np.allclose(d5['A'][:4,:4],d['A']));ck(np.all(d5['A'][:4,4]==0));ck(np.allclose(d5['Z'][:4],d['Z']))
# Explicit scalar LN and residuals, MLP per coordinate, output dot products.
def scalar_ln(v):
 m=sum(v)/len(v);var=sum((x-m)**2 for x in v)/len(v);return [(x-m)/math.sqrt(var+EPS) for x in v]
H1=np.array([scalar_ln(list(d['X'][i]+O[i])) for i in range(4)]);ck(np.allclose(H1,d['H1'],atol=1e-12))
F=np.array([[.5*max(float(x),0) for x in h] for h in H1]);ck(np.allclose(F,d['F'],atol=1e-12));H2=np.array([scalar_ln(list(h+f)) for h,f in zip(H1,F)]);ck(np.allclose(H2,d['H2'],atol=1e-12))
z=[float(BOUT[j])+sum(H2[-1,k]*WOUT[k,j] for k in range(2)) for j in range(6)]
ck(np.allclose(z,d['Z'][-1],atol=1e-12))
exp=[math.exp(x-max(z)) for x in z];prob=[x/sum(exp) for x in exp];ck(np.allclose(prob,d['probs'],atol=1e-12));ck(abs(sum(prob)-1)<1e-12)
ck(next_id==4 and TOKENS[next_id]==' sí');ck(round(100*sum(prob[:4]),1)==14.0 and round(100*prob[4],1)==62.9 and round(100*prob[5],1)==23.1);u=.85;sample=int(np.searchsorted(np.cumsum(prob),u,side='right'));ck(sample==5 and TOKENS[sample]==' no')
# Original C01 separate toy examples and old numeric values confirmed, not conflated with the 6-class toy.
old_p=softmax(np.array([2.,1.,0.]));ck(np.allclose(old_p,[.66524096,.24472847,.09003057],atol=1e-8));old_a=softmax(np.array([1/math.sqrt(2),0]));old_o=old_a@np.array([[2.,0.],[0.,4.]]);ck(np.allclose(old_o,[1.3395231,1.3209538],atol=1e-7))
# v7 relabel: same exact four compact IDs and previously audited numeric arrays.
ck(TOKENS[:4]==['¿','Tomamos',' café','?']);ck(INPUT_IDS==[0,1,2,3]);ck(TOKENS[2].startswith(' '));ck('esp·' not in Path('ES003_v7.py').read_text());ck('¿Tomamos café?' in Path('ES003_v7_apertura.py').read_text());ck('¿Es digital?' not in Path('ES003_v7.py').read_text())
base=json.loads(Path('qa/v6_numeric_baseline.json').read_text());
for old_key,new_key in [('X','X'),('Q','Q'),('K','K'),('V','V'),('S','S'),('A','A'),('O','O'),('H1','H1'),('MLP','F'),('H2','H2')]:ck(np.allclose(np.array(base[old_key]),d[new_key],rtol=0,atol=1e-14))
ck(np.allclose(base['logits'],d['Z'][-1],rtol=0,atol=1e-14));ck(np.allclose(base['probabilities'],d['probs'],rtol=0,atol=1e-14));ck(base['greedy_id']==next_id and base['sampled_id']==sample and base['sample_u']==u)
font=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf');chars=set().union(*(set(t.cmap) for t in font['cmap'].tables));na={x for x in (Path('ES003_v7.py').read_text()+Path('ES003_v7_apertura.py').read_text()) if ord(x)>127};missing=[x for x in na if ord(x) not in chars];print('missing glyph',missing);ck(not missing)
out=dict(status='PASS',assertions=n,input_fragments=TOKENS[:4],original_fictitious_ids=DISPLAY_IDS[:4],compact_ids=INPUT_IDS,vocab=TOKENS,E=E.tolist(),P=P.tolist(),X=d['X'].tolist(),Q=d['Q'].tolist(),K=d['K'].tolist(),V=d['V'].tolist(),S=d['S'].tolist(),mask=[[0 if j<=i else '-inf' for j in range(4)] for i in range(4)],A=A.tolist(),O=O.tolist(),H1=H1.tolist(),MLP=F.tolist(),H2=H2.tolist(),logits=list(z),probabilities=prob,greedy_id=next_id,sample_u=u,sampled_id=sample,prefix_invariance=True,original_C01_three_class_probabilities=old_p.tolist(),original_EP071_two_key_output=old_o.tolist(),glyphs_verified=len(na),scope='Pedagogical toy, fixed handpicked weights, single head post-norm decoder, not an LLM or official tokenizer; no real language inference.')
Path('qa/qa_numeric.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False))
