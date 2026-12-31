from src.graphs import *
import numpy as np,networkx as nx
vs=list('ABC'); ed=[('A','B'),('B','C')]
pos={'A':np.array([-2.5,2.0,0]),'B':np.array([0,2.0,0]),'C':np.array([2.5,2.0,0])}
A=np.array([[0,1,0],[1,0,1],[0,1,0]])
I=np.array([[1,0],[1,1],[0,1]])
O=np.array([[-1,0],[1,-1],[0,1]])
def diagram_mat(s,arr,cols=None,directed=False,step=None,title=''):
    a,b,nodes,lines,p=graph_shapes(vs,ed,pos,directed=directed)
    s.play(Create(a),FadeIn(b),run_time=.6)
    cols=cols or vs
    data=[['']+cols]+[[v]+[str(x) for x in row]for v,row in zip(vs,arr)]
    mat=grid_labels(data,(0,-.65),1.32,.78)
    s.play(LaggedStart(*[FadeIn(o)for o in mat],lag_ratio=.08),run_time=1.0)
    if step:
        for i,j in step:
            o=mat[i*len(data[0])+j];s.play(Indicate(o,color=AMBER,scale_factor=1.06),run_time=.50)
    if title:s.play(FadeIn(label(title,0,-3.25,25,AMBER)),run_time=.3)
    s.wait(.4)
def lists(s):
    a,b,nodes,lines,p=graph_shapes(vs,ed,pos)
    s.play(Create(a),FadeIn(b),run_time=.65)
    for i,(v,l) in enumerate(zip(vs,['B','A, C','B'])):
        s.play(nodes[v].animate.set_fill(AMBER,opacity=.25),FadeIn(pill(f'{v} : [{l}]',0,.45-i*.86,w=4.7,c=CYAN)),run_time=.55)
    s.wait(.4)
def inc_lists(s):
    a,b,nodes,lines,p=graph_shapes(vs,ed,pos)
    s.play(Create(a),FadeIn(b),run_time=.65)
    s.play(FadeIn(label('e₁',-1.25,2.45,25,AMBER)),FadeIn(label('e₂',1.25,2.45,25,AMBER)),run_time=.35)
    for i,(v,l) in enumerate(zip(vs,['e₁','e₁, e₂','e₂'])):
        s.play(nodes[v].animate.set_fill(AMBER,opacity=.25),FadeIn(pill(f'{v}: [{l}]',0,.45-i*.86,w=4.7,c=CYAN)),run_time=.55)
    s.wait(.4)
def matrixpow(s):
    g,n,nodes,lines,p=graph_shapes(vs,ed,pos);s.play(Create(g),FadeIn(n),run_time=.65)
    mat=grid_labels([['','A','B','C'],['A','0','0','0'],['B','0','0','0'],['C','0','0','0']],(0,-.65),1.32,.78);s.add(mat)
    cursor=Dot(p['A'],radius=.11,color=AMBER);s.add(cursor);counts=np.zeros((3,3),dtype=int)
    for route in ['ABA','ABC','BAB','BCB','CBA','CBC']:
        s.play(cursor.animate.move_to(p[route[0]]),run_time=.14)
        for a,b in zip(route,route[1:]):s.play(cursor.animate.move_to(p[b]),run_time=.24)
        r,c=vs.index(route[0]),vs.index(route[-1]);counts[r,c]+=1
        cell=mat[(r+1)*4+c+1];new=label(counts[r,c],*cell.get_center()[:2],size=29,c=AMBER,w=1.12)
        s.play(Transform(cell[1],new),cell[0].animate.set_stroke(AMBER,width=2),run_time=.25)
    assert np.array_equal(counts,A@A)
    s.play(FadeIn(label('A→B→A; A→B→C; B tiene dos retornos',0,-3.25,25,AMBER)),run_time=.35);s.wait(.4)
def closure(s):
    B=np.eye(3,dtype=int)+A+A@A
    diagram_mat(s,B,step=[(1,3),(3,1)],title='I+A+A² es positiva: todos alcanzables')
def social(s,mode):
    v=list('ABCDEF');e=[('A','B'),('B','C'),('C','A'),('C','D'),('D','E'),('E','F'),('F','D')]
    p={'A':np.array([-2.7,1.6,0]),'B':np.array([-2.7,-1.6,0]),'C':np.array([-1.0,0,0]),'D':np.array([1.0,0,0]),'E':np.array([2.7,1.6,0]),'F':np.array([2.7,-1.6,0])}
    cols={k:CYAN if k in 'ABC' else AMBER for k in v}
    if mode=='degree':
        g,n,nodes,lines,_=graph_shapes(v,e,p,vertex_radius=.23)
        s.play(Create(g),FadeIn(n),run_time=.8)
        for k,num in zip(v,[2,2,3,3,2,2]):
            s.play(FadeIn(label(num,*((p[k]+UP*.50)[:2]),size=25,c=AMBER)),run_time=.25)
        s.play(FadeIn(label('C y D tienen el mayor grado (3)',0,-3.25,26,AMBER)),run_time=.4);s.wait(.3)
    elif mode=='bridge':show_graph(s,v,e,list('ACDE'),positions=p,colors=cols,highlight_nodes=['C','D'],caption='Todos los caminos entre grupos usan C–D')
    elif mode=='close':show_graph(s,v,e,list('BCDE'),positions=p,colors=cols,highlight_nodes=['C','D'],caption='C: distancias 1,1,1,2,2; cercanía 5/7')
    else:show_graph(s,v,e,positions=p,colors=cols,caption='2 comunidades · 6 internos, 1 arista puente')
EPISODES={
'EP103':{'title':'Adyacencia y potencias','hook':'¿Cómo puede una matriz contar caminos?','question':'¿Cómo codificamos la red para que una computadora la analice?','rehook':'Elevá A al cuadrado: aparece información que no estaba visible.','scenes':[
('De dibujo a datos','Tres nodos conectados en cadena.','V={A,B,C}','Una lista registra vecinos desde cada nodo.\nEs compacta en grafos dispersos.',lists),
('Construí la matriz A','Filas y columnas: A, B, C.','aᵢⱼ=1 si i y j son adyacentes','G simple no dirigido: A=Aᵀ.\nEl orden de los vértices debe fijarse.',lambda s:diagram_mat(s,A,step=[(1,2),(2,1)],title='Simetría de la matriz')),
('En dirigido cambia el sentido','A→B→C, no hay arcos inversos.','aᵢⱼ=1 si i→j','Fila: origen. Columna: destino.\nLa matriz ya no tiene que ser simétrica.',lambda s:diagram_mat(s,np.triu(A),directed=True,step=[(1,2),(2,1)],title='A→B existe; B→A no')),
('A² cuenta paseos','El producto suma alternativas de dos pasos.','(A²)ᵢⱼ = Σₖ aᵢₖaₖⱼ','Incluye paseos que repiten vértices.\nNo cuenta necesariamente caminos simples.',matrixpow),
('¿Todos son alcanzables?','Sumamos potencias hasta n−1.','R=I+A+⋯+Aⁿ⁻¹','Rᵢⱼ>0 indica alcanzabilidad. I incluye\nla longitud cero, incluso en la diagonal.',closure),
]},
'EP104':{'title':'Representación por incidencia','hook':'¿Y si cada columna fuera una conexión?','question':'¿Qué información aporta una matriz de vértices por aristas?','rehook':'El signo nos dice de dónde sale y adónde llega el arco.','scenes':[
('Etiquetá las aristas','e₁ une A con B; e₂ une B con C.','Filas V · columnas E','Una lista de incidencia asocia\na cada vértice sus aristas.',inc_lists),
('Matriz rectangular','Ejemplo no dirigido, sin lazos.','B ∈ {0,1}ⁿˣᵐ','Cada columna tiene dos unos.\nLa suma por fila coincide con el grado.',lambda s:diagram_mat(s,I,['e₁','e₂'],step=[(1,1),(2,1)],title='3 filas × 2 columnas')),
('Señalá el origen y el destino','Usamos −1 al salir, +1 al llegar.','bᵢₑ=−1 origen; +1 destino','En un grafo dirigido sin lazos,\ncada columna suma cero.',lambda s:diagram_mat(s,O,['e₁','e₂'],True,step=[(1,1),(2,1)],title='A→B: −1 en A, +1 en B')),
('Cuidá el signo del balance','Comprobamos la suma de cada fila.','Σₑ bᵢₑ=ge(i)−gs(i)','Con esta convención: entrada menos salida.\nEn A: −1; B: 0; C: +1.',lambda s:diagram_mat(s,O,['e₁','e₂'],True,step=[(1,1),(2,2),(3,2)],title='Balance de filas: (−1, 0, +1)')),
('Adyacencia no es incidencia','Misma red, representaciones diferentes.','A: n×n; B: n×m','La incidencia orientada de un lazo\nes columna cero; documentar convención.',lambda s:diagram_mat(s,I,['e₁','e₂'],title='Una columna por arista; distingue paralelas'))
]},
'EP105':{'title':'Grafos sociales y centralidad','hook':'¿Más seguidores significa ser el nodo más importante?','question':'¿Cómo mide una red la importancia de sus nodos?','rehook':'Un único puente puede tener más influencia estructural que decenas de contactos.','scenes':[
('La red social es un grafo','Actores: nodos. Vínculos: aristas.','G=(V,E)','Amistad mutua: modelo no dirigido.\nSeguir a alguien: modelo dirigido.',lambda s:social(s,'community')),
('Centralidad de grado','Cuántos contactos directos tiene cada nodo.','Cd(v)=gr(v)','En esta red C y D tienen grado 3.\nNormalizado, se divide por n−1.',lambda s:social(s,'degree')),
('Centralidad de intermediación','¿Quién conecta grupos separados?','Cb(v)=Σ σₛₜ(v)/σₛₜ','Se suman pares con s,t distintos de v.\nC y D son intermediarios clave.',lambda s:social(s,'bridge')),
('Centralidad de cercanía','Menor distancia media a los demás.','Cc(v)=(n−1)/Σ d(v,u)','En red conexa, C y D tienen 5/7.\nPara redes desconectadas hay variantes.',lambda s:social(s,'close')),
('Comunidades y modularidad','Dos triángulos unidos por una arista.','Q=Σ(Lc/m−(kc/2m)²)','Para esta partición Q=5/14≈0,357.\nMayor Q indica más estructura relativa al modelo nulo.',lambda s:social(s,'community')),
]}}
CHEAT={'id':'CS038','title':'Representaciones de grafos','plates':[
{'title':'Adyacencia y alcanzabilidad','frame':'EP103_04_C.png','rows':[('Lista','Vecinos de cada vértice; dirigida: sucesores.'),('Matriz A','n×n; fila origen, columna destino. Simétrica en simple no dirigido.'),('Potencias','(A^k)ij cuenta paseos de k aristas; puede haber repeticiones.'),('Alcance','R=I+A+...+A^(n−1); Rij>0 ssi j es alcanzable desde i (longitud cero incluida).')]},
{'title':'Incidencia no dirigida','frame':'EP104_02_C.png','rows':[('Lista de incidencia','Aristas incidentes en cada vértice.'),('Matriz B','n×m; en grafo simple sin lazos, cada columna tiene dos unos.'),('Ejemplo','A–B–C: filas (1,0), (1,1), (0,1).'),('Convención','En lazos, el conteo de incidencia para grado es 2; una matriz binaria solo registra presencia.')]},
{'title':'Incidencia orientada','frame':'EP104_04_C.png','rows':[('Signo','−1 en origen, +1 en destino, 0 en otro caso.'),('Columna','Suma cero. Lazo dirigido: contribuciones se cancelan, columna cero.'),('Fila','Entrada menos salida: ge−gs con la convención anterior.'),('Ejemplo','A→B→C: suma por filas (−1,0,+1). Cambiar orden no cambia el grafo.')]},
{'title':'Centralidades y comunidades','frame':'EP105_05_C.png','rows':[('Grado','Número de conexiones; normalización simple d/(n−1).'),('Intermediación','Suma de fracciones de geodésicas que pasan por el nodo, excluyendo extremos.'),('Cercanía','Inverso de distancia media en red conexa; ajustar en redes desconectadas.'),('Modularidad','Comparación con modelo nulo. En dos triángulos unidos por puente Q=5/14; no existe umbral universal.')]},
]}


def cover(ep):
    if ep=='EP105':
        v=list('ABCDEF');e=[('A','B'),('B','C'),('C','A'),('C','D'),('D','E'),('E','F'),('F','D')];pos0={'A':np.array([-2.7,1.6,0]),'B':np.array([-2.7,-1.6,0]),'C':np.array([-1.0,0,0]),'D':np.array([1.0,0,0]),'E':np.array([2.7,1.6,0]),'F':np.array([2.7,-1.6,0])};a,b,*_=graph_shapes(v,e,pos0,colors={k:CYAN if k in 'ABC' else AMBER for k in v})
    else:
        a,b,*_=graph_shapes(vs,ed,{'A':np.array([-2.5,.6,0]),'B':np.array([0,.6,0]),'C':np.array([2.5,.6,0])})
    return VGroup(a,b,label(EPISODES[ep]['question'],0,-3.45,29,AMBER))
