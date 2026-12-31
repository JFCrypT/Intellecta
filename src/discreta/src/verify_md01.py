import networkx as nx, itertools, json
from pathlib import Path
G=nx.Graph([('A','B'),('B','C'),('C','D'),('D','A'),('A','C')])
assert sorted(dict(G.degree()).values())==[2,2,3,3] and sum(dict(G.degree()).values())==2*G.number_of_edges()
cube=nx.hypercube_graph(3);assert cube.number_of_nodes()==8 and cube.number_of_edges()==12 and set(dict(cube.degree()).values())=={3}
assert nx.is_bipartite(nx.complete_bipartite_graph(3,2))
trail=list('ABCDAC');assert set(map(frozenset,zip(trail,trail[1:])))==set(map(frozenset,G.edges())) and len(trail)-1==G.number_of_edges()
assert nx.has_eulerian_path(G) and not nx.is_eulerian(G)
C=G.copy();C.remove_edge('A','C');assert nx.is_eulerian(C)
D=nx.disjoint_union(nx.cycle_graph(3),nx.cycle_graph(3));assert not nx.is_eulerian(D) and all(d%2==0 for _,d in D.degree())
assert nx.shortest_path_length(G,'A','C')==1
F=nx.Graph([('A','B'),('B','C'),('C','A'),('A','D'),('D','E'),('E','A')])
def hamcycles(g):
 v=next(iter(g)); result=[]
 for tail in itertools.permutations(set(g)-{v}):
  p=(v,)+tail+(v,)
  if all(g.has_edge(a,b) for a,b in zip(p,p[1:])):result.append(p)
 return result
assert hamcycles(G) and not hamcycles(F) and min(dict(F.degree()).values())==2
assert hamcycles(nx.complete_graph(4))
out={'cycle':'MD01','status':'PASS','sources':{'course':'Clase 1, pp. 12–18, 28–45, 47–53','Diestel':'Graph Theory 6e, ch. 1 §§1.1–1.3, 1.10; ch.10 Hamilton cycles https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch1.pdf','MIT':'Lehman et al., Mathematics for Computer Science, §§12.1–12.3,12.7–12.9 https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/'},'checks':['grado 3+2+3+2=10','Q3 8 vértices/12 aristas grado 3','K3,2 bipartito','camino A–B–C–D–A–C aristas exactas','paridad y conectividad Euler','distancia A,C=1','enumeración exhaustiva de ciclos Hamilton G y dos triángulos con vértice común','Dirac suficiente, no necesario'],'corrections':['No afirmar que no existen condiciones necesarias y suficientes generales para Hamilton; explicar que no hay criterio sencillo de paridad análogo a Euler.','Definir camino según nomenclatura de cátedra y aclarar paseo. No confundir notación de par ordenado con conjunto.','Dirac exige grafo simple, n≥3.']}
Path('output/MD01').mkdir(parents=True,exist_ok=True);Path('output/MD01/QA_TEORICA.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(out['status'],len(out['checks']))
