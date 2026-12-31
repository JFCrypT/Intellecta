"""Independent exact verification of graph matrices and all numerical examples."""
import ast, pathlib, subprocess, re, json, hashlib
from itertools import combinations
from fractions import Fraction
import numpy as np, networkx as nx
p=pathlib.Path(__file__).resolve().parent
pdf=p.parents[2]/'Clase 2 - Representación de grafos, planaridad y grafos sociales.pdf'
def coursepage(n):return subprocess.check_output(['pdftotext','-f',str(n),'-l',str(n),'-layout',str(pdf),'-'],text=True)
def read_edges(n):
 s=coursepage(n);a=s.index('add_edges([');b=s.index('])',a)
 # numerical pair or labeled triple
 return [(int(u),int(v)) for u,v in re.findall(r'\((\d+),\s*(\d+)(?:,\s*"e\d+")?\)',s[a:b])]
E=read_edges(5); assert E==read_edges(6)==read_edges(17)==[(1,3),(2,3),(2,1),(3,4),(4,5),(5,5)]
def literal_assign(path,k):
 for a in ast.parse(path.read_text()).body:
  if isinstance(a,ast.Assign) and any(isinstance(t,ast.Name) and t.id==k for t in a.targets):
   return ast.literal_eval(a.value)
assert E==literal_assign(p/'md02_v3.py','E')==literal_assign(p/'cs038.py','E')
V=list(range(1,6));G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(E);D=nx.DiGraph();D.add_nodes_from(V);D.add_edges_from(E)
A=nx.to_numpy_array(G,nodelist=V,dtype=int);ad=nx.to_numpy_array(D,nodelist=V,dtype=int)
def walks(g,a,b,k):
 if k==0:return int(a==b)
 return sum(walks(g,n,b,k-1) for n in g.neighbors(a))
count=0
for graph,M in [(G,A),(D,ad)]:
 for k in range(5):
  m=np.linalg.matrix_power(M,k)
  for a in V:
   for b in V:
    assert m[a-1,b-1]==walks(graph,a,b,k);count+=1
R=sum(np.linalg.matrix_power(A,k) for k in range(5));Rd=sum(np.linalg.matrix_power(ad,k) for k in range(5))
for i in V:
 for j in V:
  assert (R[i-1,j-1]>0)==nx.has_path(G,i,j)
  assert (Rd[i-1,j-1]>0)==nx.has_path(D,i,j)
assert A[4,4]==1 and G.degree(5)==3
B=np.array([[int(v in e) for e in E]for v in V])
O=np.array([[int(v==e[1])-int(v==e[0]) for e in E]for v in V])
assert list(B.sum(axis=0))==[2,2,2,2,2,1] and list(B.sum(axis=1))==[2,2,3,2,2]
assert list(O.sum(axis=0))==[0]*6 and list(O.sum(axis=1))==[0,-2,1,0,1]
assert all(O.sum(axis=1)[n-1]==D.in_degree(n)-D.out_degree(n) for n in V)
# Exact independent geodesic enumeration; no normalization ambiguity.
SE=literal_assign(p/'md02_v3.py','SE');assert SE==literal_assign(p/'cs038.py','SE')
S=nx.Graph(SE); community=[set('ABC'),set('DEF')]
bet={};cl={}
for v in S:
 total=Fraction(0)
 for a,b in combinations(set(S)-{v},2):
  paths=list(nx.all_shortest_paths(S,a,b));total+=Fraction(sum(v in route[1:-1] for route in paths),len(paths))
 bet[v]=total;cl[v]=Fraction(len(S)-1,sum(nx.shortest_path_length(S,v,u) for u in S if u!=v))
assert bet=={v:6 if v in 'CD' else 0 for v in S}
assert cl=={v:Fraction(5,7) if v in 'CD' else Fraction(1,2) for v in S}
m=S.number_of_edges();Q=sum(Fraction(S.subgraph(c).number_of_edges(),m)-Fraction(sum(S.degree(v) for v in c),2*m)**2 for c in community)
assert Q==Fraction(5,14)
assert abs(nx.community.modularity(S,community)-float(Q))<1e-12
out={'status':'PASS','course_pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'course_pages':[5,6,8,9,12,14,15,17,19,20,21,42,43,44],'course_edge_order':E,'undirected_adjacency':A.tolist(),'directed_adjacency':ad.tolist(),'A2':(A@A).tolist(),'R':R.tolist(),'directed_R':Rd.tolist(),'walk_counts_exhaustively_checked':count,'binary_incidence':B.tolist(),'oriented_incidence':O.tolist(),'in_minus_out':O.sum(axis=1).tolist(),'social_degree':dict(S.degree()),'social_betweenness':{v:str(x)for v,x in bet.items()},'social_closeness':{v:str(x)for v,x in cl.items()},'modularity':str(Q)}
(p/'qa_theory.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
