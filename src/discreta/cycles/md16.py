from src.logic import *
from src.gate_symbols import gate_live, gallery, nand_circuit
def minmax(s,kind='min'):
    vals=BITS;rows=[['ABC','f','término']]
    for a,b,c in vals:
        v=f(a,b,c);p=''.join(k if bit else '¬'+k for bit,k in zip((a,b,c),'ABC'))if kind=='min' else ' + '.join('¬'+k if bit else k for bit,k in zip((a,b,c),'ABC'))
        rows.append([f'{a}{b}{c}',str(v),p if v==(kind=='min') else '—'])
    g=grid_labels(rows,(0,.18),2.45,.68)
    for i,row in enumerate(rows):s.play(FadeIn(VGroup(*g[3*i:3*i+3])),run_time=.19)
    for i,row in enumerate(rows[1:],1):
        if row[-1]!='—':s.play(Indicate(g[3*i+2],color=AMBER),run_time=.14)
    s.add(label('Filas f=1 → minitérminos' if kind=='min' else 'Filas f=0 → maxitérminos',0,-3.2,28,AMBER));s.wait(.4)
def wrap(s):
    cols=['00','01','11','10'];rows=[['A\\BC']+cols,['0','1','0','0','1'],['1','0','0','0','0']]
    g=grid_labels(rows,(0,.65),1.37,1.1)
    s.play(FadeIn(g),run_time=.5)
    u,v=g[6],g[9];s.play(Create(SurroundingRectangle(u,buff=.04,color=AMBER)),Create(SurroundingRectangle(v,buff=.04,color=AMBER)),run_time=.55)
    a=u.get_top();b=v.get_top();curve=ArcBetweenPoints(a,b,angle=-PI/2,color=AMBER,stroke_width=4);s.play(Create(curve),run_time=.65)
    s.add(label('00 y 10 difieren en un bit',0,-2.25,28,AMBER),label('A=0, C=0 → ¬A¬C',0,-3.1,30,CYAN));s.wait(.4)
def nandnet(s):
    x=-2.9
    a=pill('A',x,2.2,w=1.05,c=CYAN,size=30);b=pill('B',x,1.1,w=1.05,c=CYAN,size=30);c=pill('C',x,-1.65,w=1.05,c=CYAN,size=30)
    g1=pill('NAND',-.75,1.65,w=2.3,h=1.1,c=AMBER,size=26);g2=pill('NAND',-.75,-1.65,w=2.3,h=1.1,c=AMBER,size=26);g3=pill('NAND',2.35,0,w=2.4,h=1.2,c=CYAN,size=27)
    s.add(a,b,c);s.play(FadeIn(g1),FadeIn(g2),FadeIn(g3),run_time=.55)
    wires=VGroup(Line(a.get_right(),g1.get_left()+UP*.25,color=EDGE),Line(b.get_right(),g1.get_left()+DOWN*.25,color=EDGE),Line(c.get_right(),[-1.9,-1.65,0],color=EDGE),Line([-2.0,-1.65,0],[-2,-1.35,0],color=EDGE),Line([-2,-1.35,0],g2.get_left()+UP*.3,color=EDGE),Line(g1.get_right(),g3.get_left()+UP*.3,color=EDGE),Line(g2.get_right(),g3.get_left()+DOWN*.3,color=EDGE))
    s.play(Create(wires),run_time=.65)
    s.add(label('¬(AB)',.25,2.35,22,AMBER),label('¬C',.55,-2.12,22,AMBER));s.play(FadeIn(label('Y = NAND(¬(AB), ¬C) = AB+C',0,-3.2,27,AMBER)),run_time=.5);s.wait(.4)
def cover(ep):return VGroup(label({'EP145':'Σm  ↔  ΠM','EP146':'UNA COMPUERTA BASTA','EP147':'AGRUPÁ LOS UNOS'}[ep],0,1.4,44,CYAN),label(EPISODES[ep]['question'],0,-2.6,31,AMBER))
EPISODES={
'EP145':{'title':'Formas normales disyuntiva y conjuntiva','hook':'¿Cómo se transforma cualquier tabla de verdad en una expresión?','question':'¿Qué distingue minitérminos y maxitérminos?','rehook':'Las filas con cero también describen completamente una función.','scenes':[
('Minitérmino','Conjunción que vale 1 en una única fila.','m₅=A¬BC; ABC=101','Cada variable aparece una vez.\nBit 1 directo; bit 0 complementado.',lambda s:minmax(s,'min')),
('Forma disyuntiva canónica','Sumar los minitérminos de las filas f=1.','f=Σm(1,3,5,6,7)','f=¬A¬BC+¬ABC+A¬BC+AB¬C+ABC.\nEl ejemplo equivale a AB+C.',lambda s:minmax(s,'min')),
('Maxitérmino','Disyunción que vale 0 en una única fila.','M₂=A+¬B+C; ABC=010','Bit 0 directo; bit 1 complementado.\nIncluye todas las variables.',lambda s:minmax(s,'max')),
('Forma conjuntiva canónica','Multiplicar maxitérminos de filas f=0.','f=ΠM(0,2,4)','(A+B+C)(A+¬B+C)(¬A+B+C).\nProducto de sumas, no suma.',lambda s:minmax(s,'max')),
('Misma función','Comparar las ocho entradas.','Σm(1,3,5,6,7)=ΠM(0,2,4)=AB+C','La forma canónica no es necesariamente mínima.\nSOP y POS no siempre son únicas si no canónicas.',table)]},
'EP146':{'title':'NAND y NOR: completitud funcional','hook':'¿Podemos construir cualquier circuito lógico con una sola clase de compuerta?','question':'¿Por qué NAND y NOR son funcionalmente completas?','rehook':'Conectar juntas las entradas de NAND o NOR produce NOT.','scenes':[
('NAND','Salida complemento de AND.','A NAND B=¬(AB)','Solo da cero si A=B=1.\nEs una operación de dos entradas.',lambda s:gate_live(s,'NAND')),
('NOR','Salida complemento de OR.','A NOR B=¬(A+B)','Solo da uno si A=B=0.\nTambién es funcionalmente completa.',lambda s:gate_live(s,'NOR')),
('Construir con NAND','Expresar NOT, AND y OR.','¬A=A NAND A','AND=NAND(NAND(A,B),NAND(A,B)).\nOR=NAND(NAND(A,A),NAND(B,B)).',lambda s:steps(s,['¬A=NAND(A,A)','t=NAND(A,B)','AB=NAND(t,t)','A+B=NAND(¬A,¬B)'])),
('Construir con NOR','Expresar NOT, OR y AND.','¬A=A NOR A','OR=NOR(NOR(A,B),NOR(A,B)).\nAND=NOR(NOR(A,A),NOR(B,B)).',lambda s:steps(s,['¬A=NOR(A,A)','t=NOR(A,B)','A+B=NOR(t,t)','AB=NOR(¬A,¬B)'])),
('Red NAND para AB+C','Tres NAND de dos entradas.','Y=NAND(NAND(A,B),NAND(C,C))','C alimenta ambas entradas de la segunda NAND.\nPor De Morgan, Y=AB+C.',nand_circuit),
('Comparar los símbolos','NAND y NOR son diferentes funciones.','¬(AB) ≠ ¬(A+B)','Círculo de inversión en salida.\nEl contorno distingue AND de OR.',lambda s:gallery(s,('NAND','NOR')))]},
'EP147':{'title':'Mapas de Karnaugh','hook':'¿Por qué el orden 00,01,11,10 puede reducir un circuito?','question':'¿Cómo detectamos términos que se pueden eliminar?','rehook':'Los bordes opuestos son adyacentes: la tabla se comporta cíclicamente.','scenes':[
('Orden Gray','Tabla en dos filas A y cuatro columnas BC.','BC: 00,01,11,10','Cada celda es un minitérmino.\nAdyacentes difieren exactamente en un bit.',kmap),
('Agrupaciones potencias de 2','En SOP agrupamos los unos, con solapamiento.','Grupo 1, 2, 4, 8, …','Un grupo elimina variables que cambian.\nNo se incluyen ceros al agrupar unos.',kmap),
('Simplificación concreta','f=Σm(1,3,5,6,7).','4 celdas → C; 2 celdas → AB','Cubre todos los unos y ningún cero.\nEl resultado es f=C+AB.',kmap),
('Adyacencia por bordes','La primera y última columna son vecinas.','m₀+m₂ = ¬A¬C','Para esta función distinta, B cambia.\nSe conserva A=0 y C=0.',wrap),
('Verificación','Reevaluar expresión y mapa.','f=AB+C','Cinco combinaciones dan uno.\nLos grupos máximos ayudan a reducir términos.',table)]}}
CHEAT={'id':'CS052','title':'Formas normales, NAND/NOR y Karnaugh','plates':[
{'title':'Formas normales canónicas','frame':'EP145_02_C.png','rows':[('SOP','OR de minitérminos de filas f=1. Cada minitérmino incluye todas las variables.'),('POS','AND de maxitérminos de filas f=0. Cada maxitérmino incluye todas las variables.'),('Ejemplo','f=Σm(1,3,5,6,7)=ΠM(0,2,4).'),('Validez','Canónica ≠ mínima; para constantes usar 0 o 1.')]},
{'title':'Símbolos NAND y NOR','frame':'EP146_06_C.png','rows':[('NAND','Y=¬(AB). Símbolo AND con círculo de negación.'),('NOR','Y=¬(A+B). Símbolo OR con círculo de negación.'),('NAND','00,01,10→1; 11→0.'),('NOR','00→1; 01,10,11→0.')]},
{'title':'Completitud funcional','frame':'EP146_05_C.png','rows':[('NAND','¬(AB); NOT=NAND(A,A); AND=NAND(t,t), t=NAND(A,B).'),('OR con NAND','NAND(NAND(A,A),NAND(B,B)).'),('NOR','¬(A+B); NOT=NOR(A,A); OR=NOR(t,t), t=NOR(A,B).'),('AND con NOR','NOR(NOR(A,A),NOR(B,B)).')]},
{'title':'Karnaugh','frame':'EP147_03_C.png','rows':[('Gray','Columnas 00,01,11,10; filas A=0,1.'),('Agrupar','Uno, dos, cuatro, etc. celdas adyacentes. Se permite superposición y envoltura.'),('Ejemplo','Σm(1,3,5,6,7): grupo C y grupo AB → C+AB.'),('POS','Agrupar ceros para simplificar producto de sumas.')]},
{'title':'Comprobación y construcción','frame':'EP147_04_C.png','rows':[('Borde','m₀+m₂=¬A¬C; cambia B.'),('Equivalencia','Comparar tabla completa antes y después.'),('Red','f=AB+C=NAND(NAND(A,B),NAND(C,C)).'),('Precisión','Menos términos no garantiza menor retardo; considerar tecnología y riesgos.')]},
]}
