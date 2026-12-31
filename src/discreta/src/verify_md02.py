import numpy as np,networkx as nx,json
from pathlib import Path
A=np.array([[0,1,0],[1,0,1],[0,1,0]])
assert np.array_equal(A@A,np.array([[1,0,1],[0,2,0],[1,0,1]]))
assert np.all(np.eye(3,dtype=int)+A+A@A>0)
O=np.array([[-1,0],[1,-1],[0,1]])
D=nx.DiGraph([('A','B'),('B','C')]);assert np.array_equal(nx.incidence_matrix(D,nodelist=list('ABC'),edgelist=[('A','B'),('B','C')],oriented=True).toarray(),O)
assert tuple(O.sum(axis=1))==(-1,0,1) and np.all(O.sum(axis=0)==0)
G=nx.Graph([('A','B'),('B','C'),('C','A'),('C','D'),('D','E'),('E','F'),('F','D')])
assert abs(nx.closeness_centrality(G)['C']-5/7)<1e-12
assert nx.betweenness_centrality(G)['C']==nx.betweenness_centrality(G)['D']==max(nx.betweenness_centrality(G).values())
assert abs(nx.community.modularity(G,[set('ABC'),set('DEF')])-5/14)<1e-12
out={'status':'PASS','source_course':'Clase 2 pp. 4–24, 42–44','sources':['https://networkx.org/documentation/stable/reference/generated/networkx.linalg.graphmatrix.incidence_matrix.html','https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.quality.modularity.html','https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.closeness_centrality.html','https://networkx.org/documentation/networkx-3.4/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html','Diestel Graph Theory 6e Ch.1; MIT Math for Computer Science §12'], 'checks':['A² exacta','alcance I+A+A²','incidencia orientada y signos','cercanía 5/7','intermediación C,D','modularidad 5/14'],'corrections':['Clase 2 p.15: para alcance diagonal agregar I (camino longitud 0); sin I examinar pares diferentes; n=2 es contraejemplo a diagonal positiva.','Clase 2 p.21: con −1 origen y +1 destino, suma fila es ge−gs, no gs−ge; lazo cancela y puede conservarse columna cero.','Clase 2 p.44: modularidad más positiva significa mayor concentración relativa al modelo nulo, no valores pequeños; no umbral universal.']}
Path('output/MD02').mkdir(parents=True,exist_ok=True);Path('output/MD02/QA_TEORICA.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('PASS',len(out['checks']))
