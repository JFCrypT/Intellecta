"""Independent structural, arithmetic, coloring and media checks for MD03 v3."""
from pathlib import Path
from collections import Counter
import json,subprocess,hashlib,itertools,re,math
from PIL import Image
import networkx as nx
from md03_models import *
here=Path(__file__).resolve().parent
base=here.parents[2]
p2=base/'Clase 2 - Representación de grafos, planaridad y grafos sociales.pdf'
p4=base/'Clase 4 - Coloración de grafos planares, número cromático y teorema de los cuatro colores.pdf'
assert p2.exists() and p4.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def g(V,E):
 G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(E);return G
def e_set(E):return {frozenset(e) for e in E}
def pdftext(p,first,last):return subprocess.check_output(['pdftotext','-layout','-f',str(first),'-l',str(last),str(p),'-'],text=True)
# The literal course code for complete and complete-bipartite graph examples.
code28=pdftext(p2,28,28);code30=pdftext(p2,30,30);code32=pdftext(p2,32,32)
num=lambda code:{frozenset((a,b)) for a,b in re.findall(r'\((\d+),\s*(\d+)\)',code)}
assert num(code28)==e_set(K4E)
assert num(code30)==e_set(K5E)
pair33={frozenset((a,b)) for a,b in re.findall(r"\('(v[123])',\s*'(u[123])'\)",code32)}
assert pair33==e_set(K33E),(pair33,e_set(K33E))
k7code=pdftext(p4,10,10)
K7V=list('1234567');K7E=list(itertools.combinations(K7V,2))
assert num(k7code)==e_set(K7E)
graphs={label:g(V,E)for label,V,E in [('K4',K4V,K4E),('K5',K5V,K5E),('K33',K33V,K33E),
 ('Q3',QV,QE),('G1',G1V,G1E),('G2',G2V,G2E),('Map',MAPV,MAPE),('C5',CV,CE),('K7',K7V,K7E)]}
for name,expected in {'K4':True,'K5':False,'K33':False,'Q3':True,'G1':True,'G2':True,'Map':True,'C5':True,'K7':False}.items():
 assert nx.check_planarity(graphs[name])[0]==expected
assert len(K4E)==6 and len(K5E)==10 and len(K33E)==9 and len(QE)==12
assert 10>3*5-6 and 9<=3*6-6 and 9>2*6-4 and nx.is_bipartite(graphs['K33'])
assert all(nx.triangles(graphs['K33'])[v]==0 for v in K33V)
# Euler and face incidences exact. Source p35 Q3 labeling, p29 K4 exact graph.
def check_faces(V,E,F):
 counts=Counter(frozenset((a,b)) for face in F for a,b in zip(face,face[1:]+face[:1]))
 assert set(counts)==e_set(E) and set(counts.values())=={2}
 assert len(V)-len(E)+len(F)==2
 return {'faces':len(F),'face_sides':sum(len(f) for f in F),'each_edge_two_sides':True}
qface=check_faces(QV,QE,QF)
kface=check_faces(K4V,K4E,[['1','2','4'],['2','3','4'],['3','1','4'],['1','3','2']])
assert qface['face_sides']==24 and kface['face_sides']==12
assert 3*4==2*6 and 4*6==2*12
# Geometric crossing count of nonincident edges in actual K4 square and redrawing.
def orient(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def crosses(a,b,c,d):return orient(a,b,c)*orient(a,b,d)<-1e-9 and orient(c,d,a)*orient(c,d,b)<-1e-9
def crossing(paths):
 pairs=[]
 for (e,ep),(f,fp) in itertools.combinations(paths.items(),2):
  if e&f:continue
  if any(crosses(a,b,c,d) for a,b in zip(ep,ep[1:]) for c,d in zip(fp,fp[1:])):pairs.append([sorted(e),sorted(f)])
 return pairs
straight={frozenset((a,b)):[K4S[a],K4S[b]] for a,b in K4E}
assert len(crossing(straight))==1
reroute=dict(straight)
reroute[frozenset(('2','4'))]=[K4S['2'],(2.5,4.25),(-3.45,4.25),(-3.45,-1.35),K4S['4']]
assert not crossing(reroute)
assert not crossing({frozenset((a,b)):[QP[a],QP[b]] for a,b in QE})
# No crossings of sampled nonincident edges in actual class-style map diagram.
MP={k:((x-191)*.033,(445-y)*.028) for k,(x,y) in MAPXY.items()}
def cubic(a,b,c,d):
 return [tuple((1-t)**3*a[j]+3*(1-t)**2*t*b[j]+3*(1-t)*t*t*c[j]+t**3*d[j] for j in range(2)) for t in [i/120 for i in range(121)]]
mpaths={frozenset((a,b)):[MP[a],MP[b]] for a,b in MAPE}
mpaths[frozenset(("PER","BRA"))]=cubic(MP["PER"],(-1.,2.2),(1.5,0),MP["BRA"])
mpaths[frozenset(("ARG","BRA"))]=cubic(MP["ARG"],(1.75,-3.),(2.8,-1.65),MP["BRA"])
assert not crossing(mpaths)
# Subdivision preserves obstruction: suppress added degree-2 vertex to recover K3,3.
S=graphs['K33'].copy();S.remove_edge('v1','u1');S.add_edges_from([('v1','w1'),('w1','u1')])
assert S.degree('w1')==2 and len(S)==7 and S.number_of_edges()==10 and not nx.check_planarity(S)[0]
a,b=list(S['w1']);S.remove_node('w1');S.add_edge(a,b)
assert e_set(S.edges())==e_set(K33E)
# Exact p15/p16/p17 class graphs independently transcribed from slides.
g1_ind=[('a','b'),('b','c'),('c','d'),('d','e'),('e','f'),('f','g'),('g','h'),('h','a'),('a','c'),('a','g'),('a','e'),('c','g'),('c','e'),('g','e')]
g2_ind=[('a','j'),('a','b'),('a','c'),('b','c'),('b','d'),('c','g'),('d','h'),('d','e'),('d','f'),('e','f'),('e','g'),('f','g'),('g','i'),('h','i'),('h','j'),('i','j')]
assert e_set(g1_ind)==e_set(G1E) and e_set(g2_ind)==e_set(G2E)
assert G1COL=={'a':1,'b':3,'c':2,'d':4,'e':3,'f':1,'g':4,'h':2}
def conflicts(E,C):return [e for e in E if C[e[0]]==C[e[1]]]
assert not conflicts(G1E,G1COL) and conflicts(G2E,G2COL3)==[('a','j')] and not conflicts(G2E,G2COL4)
# Exhaustive backtracking (independent assignment search) proves finite examples, not general theorems.
def k_coloring(G,k):
 order=sorted(G.nodes(),key=lambda v:(-G.degree(v),str(v)));colors={};calls=0
 def rec(i):
  nonlocal calls
  calls+=1
  if i==len(order):return dict(colors)
  v=order[i];forbidden={colors[n] for n in G[v] if n in colors}
  for c in range(1,k+1):
   if c not in forbidden:
    colors[v]=c;res=rec(i+1)
    if res is not None:return res
    colors.pop(v,None)
  return None
 answer=rec(0)
 return answer,calls
chrom={}
for name,chi in [('C5',3),('K4',4),('K7',7),('G1',4),('G2',4),('Map',4)]:
 impossible,c1=k_coloring(graphs[name],chi-1);possible,c2=k_coloring(graphs[name],chi)
 assert impossible is None and possible is not None and not conflicts(graphs[name].edges(),possible)
 chrom[name]={'chi':chi,'backtracking_calls_lower':c1,'backtracking_calls_witness':c2,'witness':possible}
# Exact geometry model: common polyline segments between the 13 mainland regions
# independently reconstructed from filtered Natural Earth source rings.
geo=json.loads((here/'south_america_class_regions.json').read_text())
def segs(ring):
 return {tuple(sorted([tuple(round(c,6) for c in a),tuple(round(c,6) for c in b)])) for a,b in zip(ring,ring[1:])}
ss={k:segs(ring) for k,ring in geo['regions'].items()}
borders=[(a,b) for a,b in itertools.combinations(ss,2) if ss[a]&ss[b]]
assert len(ss)==13 and len(borders)==25 and e_set(borders)==e_set(MAPE)
assert not conflicts(MAPE,MAPCOL)
assert set(MAPCOL)==set(MAPV)
# Supplementary formula checks for reference sheet, not a proof of general statements.
for n in range(3,9):
 c=nx.cycle_graph(n);w=nx.wheel_graph(n+1)
 cc=2 if n%2==0 else 3;wc=3 if n%2==0 else 4
 assert k_coloring(c,cc-1)[0] is None and k_coloring(c,cc)[0] is not None
 assert k_coloring(w,wc-1)[0] is None and k_coloring(w,wc)[0] is not None
files={}
for p in sorted((here/'videos').glob('*.mp4')):
 meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames','-show_entries','format=duration,size','-of','json',str(p)]))
 assert len(meta['streams'])==1 and meta['streams'][0]['codec_type']=='video'
 assert (meta['streams'][0]['width'],meta['streams'][0]['height'],meta['streams'][0]['avg_frame_rate'])==(540,960,'24/1')
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
 files[str(p.relative_to(here))]={'sha256':sha(p),'bytes':p.stat().st_size,'probe':meta,'decode':'PASS'}
for p in sorted((here/'CS039').glob('*.png')):
 with Image.open(p) as im:im.verify()
 with Image.open(p) as im:assert im.size==(1080,1350)
 files[str(p.relative_to(here))]={'sha256':sha(p),'bytes':p.stat().st_size,'size':[1080,1350],'decode':'PASS'}
assert len(files)==10
for f in ['md03_models.py','md03_scenes.py','cs039.py','qa_md03_v3.py','south_america_class_regions.json']:
 p=here/f;files[f]={'sha256':sha(p),'bytes':p.stat().st_size}
report={'estado':'PASS teórico, fidelidad de ejemplos concretos y decodificación; las demostraciones de teoremas generales se fundamentan en fuentes, no en las muestras.',
 'version':'MD03 v3.0','files':files,
 'fuentes':[{'material':'Clase 2 (privado)','paginas':'26–40: K4/K5/K3,3 y Q3, cotas, Kuratowski, subdivisión','sha256':sha(p2)},{'material':'Clase 4 (privado)','paginas':'4–20: mapa continental, K7, reglas, G1/G2 y cuatro colores','sha256':sha(p4)},
 {'fuente':'Diestel, Graph Theory, 6a ed., cap.4 §4.2 y §4.4','url':'https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf'},
 {'fuente':'Diestel, Graph Theory, cap.5 §5.1','url':'https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch5.pdf'},
 {'fuente':'MIT OCW Mathematics for Computer Science, 2015, cap.12 Euler and planar graphs','url':'https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf'},
 {'fuente':'MIT OCW 6.1200J, Lecture 11 Graphs and Coloring','url':'https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec11.pdf'},
 {'fuente':'Robertson, Sanders, Seymour y Thomas, The Four-Colour Theorem, JCTB 70 (1997)','url':'https://thomas.math.gatech.edu/PAP/fc.pdf'},
 {'fuente':'Natural Earth 1:110m Admin 0 map units, dominio público; modelo continental de 13 regiones, no cartografía oficial','url':'https://www.naturalearthdata.com/downloads/110m-cultural-vectors/','licencia':'https://www.naturalearthdata.com/about/terms-of-use/','data':'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_map_units.geojson'}],
 'verificaciones':{'grafo':{name:{'vertices':len(G),'aristas':G.number_of_edges(),'planar':nx.check_planarity(G)[0]} for name,G in graphs.items()},
 'K4':{'cruces_iniciales':1,'cruces_dibujo_final':0},'Q3':qface,'K4 Euler':kface,
 'K33 subdividido':{'w1_grado':2,'no_planar':True,'supresion_w1_recupera_K33':True},
 'chromatic':chrom,'G2_intento_3':{'conflicto_unico':['a','j'],'asignacion_4_valida':G2COL4},
 'map':{'regiones':13,'fronteras_comunes':25,'coinciden_con_modelo':True,'cruces_no_incidentes_muestreados':0,'coloracion_exacta_particion_clase':MAPCOL},
 'referencia_Cn_Wn':{'n_verificados':list(range(3,9)),'resultados':'PASS'}}}
(here/'qa'/'QA_MD03_v3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report['verificaciones'],ensure_ascii=False,indent=2))
