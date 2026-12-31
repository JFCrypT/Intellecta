import networkx as nx,itertools,json
from pathlib import Path
K4=nx.complete_graph(4);K5=nx.complete_graph(5);K33=nx.complete_bipartite_graph(3,3)
assert nx.check_planarity(K4)[0] and not nx.check_planarity(K5)[0] and not nx.check_planarity(K33)[0]
assert 10>3*5-6 and 9>2*6-4 and 4-6+4==2
S=K33.copy();S.remove_edge(0,3);S.add_edges_from([(0,6),(6,3)]);assert not nx.check_planarity(S)[0] and S.degree(6)==2
def chromatic(G):
 nodes=list(G)
 for k in range(1,len(nodes)+1):
  for cols in itertools.product(range(k),repeat=len(nodes)):
   d=dict(zip(nodes,cols))
   if all(d[a]!=d[b] for a,b in G.edges()):return k
assert chromatic(nx.cycle_graph(5))==3 and chromatic(K4)==4
d={'status':'PASS','source_course':'Clase 2 pp. 26–40, Clase 4 pp. 4–20','sources':['Diestel, Graph Theory 6e ch.4 §4.2,§4.4, ch.5 §5.1 https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf','https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch5.pdf'], 'checks':['Planarity K4,K5,K3,3','Euler 4−6+4=2','edge bounds','subdivision of K3,3 nonplanar','exhaustive coloring C5 and K4'], 'notes':['3D tetrahedra illustrate same abstract K4; not evidence of embedding in plane.','Kuratowski subdivision not minor; all graphs finite simple.','Four-color theorem cited, examples do not prove it.']}
Path('output/MD03').mkdir(parents=True,exist_ok=True);Path('output/MD03/QA_TEORICA.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));print('PASS',len(d['checks']))
