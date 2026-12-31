from src.logic import *
from src.gate_symbols import gallery, gate_live
def cover(ep):return VGroup(label({'EP142':'0  AND  1','EP143':'2³ = 8 ESTADOS','EP144':'¬(A+B)=¬A·¬B'}[ep],0,1.5,46,CYAN),label(EPISODES[ep]['question'],0,-2.6,31,AMBER))
EPISODES={
'EP142':{'title':'Álgebra de Boole','hook':'¿Por qué uno más uno puede ser uno?','question':'¿Qué reglas rigen la aritmética booleana?','rehook':'El mismo álgebra modela proposiciones, conjuntos y circuitos.','scenes':[
('Dos valores y tres operaciones','En B={0,1}, + es OR y · es AND.','A+B; A·B; ¬A','La notación + es booleana, no suma entera.\nXOR es otra operación.',logic_truth),
('Compuertas AND, OR y XOR','Símbolos esquemáticos de dos entradas.','Y=AB; Y=A+B; Y=A⊕B','Cada símbolo define una función distinta.\nLas líneas A y B son entradas; Y es salida.',lambda s:gallery(s,('AND','OR','XOR'))),
('OR como unión','Pertenencia a A o B, inclusive.','A+B ↔ A∪B','El 1 indica pertenencia.\nSe incluyen las dos regiones y su intersección.',lambda s:venn(s,'or')),
('AND como intersección','Pertenencia simultánea.','AB ↔ A∩B','Conmutatividad y asociatividad.\nIdentidades A+0=A y A·1=A.',lambda s:venn(s,'and')),
('Complemento e idempotencia','Negar intercambia 0 y 1.','A+¬A=1; A¬A=0','A+A=A; AA=A.\nA+1=1; A·0=0.',lambda s:steps(s,['A+0=A','A·1=A','A+¬A=1','A·¬A=0'])),
('Negación y equivalencia','NOT tiene una entrada; XNOR tiene dos.','Y=¬A; Y=¬(A⊕B)','El círculo en salida indica negación.\nXNOR vale uno cuando A=B.',lambda s:gallery(s,('NOT','XNOR'))),
('Dualidad','Intercambiar + ↔ · y 0 ↔ 1.','A+AB=A ↔ A(A+B)=A','Ambas leyes son absorción.\nEl complemento conserva su papel.',lambda s:steps(s,['A+AB=A','Cambiar + por ·','Cambiar · por +','A(A+B)=A']))]},
'EP143':{'title':'Funciones booleanas y tablas de verdad','hook':'¿Cuántos casos hacen falta para describir un circuito digital?','question':'¿Cómo se representa una función lógica completa?','rehook':'Una tabla y un cubo de estados contienen la misma información.','scenes':[
('Dominio de la función','n entradas y una salida lógica.','f:Bⁿ→B; |Bⁿ|=2ⁿ','Las n-uplas se enumeran en binario.\nPara n=3 hay ocho combinaciones.',cube),
('Tabla de verdad','Ejemplo f(A,B,C)=AB+C.','f=1 en 001,011,101,110,111','Cada fila indica un caso de entrada.\nLa salida depende solo de esa combinación.',table),
('Función en el cubo 3D','Vértices etiquetados ABC.','5 vértices satisfacen f=1','Las aristas unen estados a distancia Hamming 1.\nGirar la proyección permite ver las 8 entradas.',cube),
('XOR y XNOR','XOR detecta entradas distintas; XNOR iguales.','A⊕B=A¬B+¬AB','Para dos entradas, XOR tiene dos unos.\nXNOR es el complemento de XOR.',lambda s:venn(s,'xor')),
('Igualdad de funciones','Dos expresiones pueden tener la misma tabla.','AB+C=(A+C)(B+C)','Distributividad booleana en ambos sentidos.\nComprobar las ocho combinaciones.',table)]},
'EP144':{'title':'Leyes de De Morgan y simplificación','hook':'¿Cómo podemos hacer un circuito equivalente con menos compuertas?','question':'¿Cómo se demuestra que dos expresiones son iguales?','rehook':'Negar una unión equivale a intersectar los complementos.','scenes':[
('Primera ley','Complemento de una unión.','¬(A+B)=¬A·¬B','La región ámbar está fuera de A y de B.\nAmbos lados describen la misma función.',lambda s:venn(s,'nor')),
('Segunda ley','Complemento de una intersección.','¬(AB)=¬A+¬B','Negar AND es NAND.\nCada lado vale cero solo cuando A=B=1.',lambda s:gate_live(s,'NAND')),
('Factorizar y absorber','A(A+B)=A; A+AB=A.','AB+A¬B=A(B+¬B)=A','Usamos distributividad y complemento.\nNo se cambia la función original.',lambda s:steps(s,['AB+A¬B','A(B+¬B)','A·1','A'])),
('Ejemplo de tres entradas','La forma de producto puede expandirse.','(A+C)(B+C)=AB+AC+BC+C','Por absorción de C: f=AB+C.\nLas ocho filas permanecen iguales.',table),
('Verificar equivalencia','No basta parecer más corto.','f=g ⇔ f(x)=g(x) para toda x∈Bⁿ','La tabla es exhaustiva para n finito.\nPara grandes n se usan métodos simbólicos.',cube)]}}
CHEAT={'id':'CS051','title':'Álgebra y funciones booleanas','plates':[
{'title':'Operaciones básicas','frame':'EP142_01_C.png','rows':[('B','B={0,1}; OR +, AND ·, NOT ¬. OR no es XOR.'),('Identidades','A+0=A, A·1=A, A+1=1, A·0=0.'),('Complemento','A+¬A=1, A¬A=0, ¬¬A=A.'),('Idempotencia','A+A=A, AA=A.')]},
{'title':'Compuertas AND, OR, XOR','frame':'EP142_02_C.png','rows':[('AND','Y=AB. Salida 1 solo si A=B=1.'),('OR','Y=A+B. Salida 1 si al menos una entrada vale 1.'),('XOR','Y=A⊕B. Salida 1 si A≠B.'),('Símbolos','Entradas a izquierda, salida Y a derecha.')]},
{'title':'NOT y XNOR','frame':'EP142_06_C.png','rows':[('NOT','Y=¬A. Una sola entrada.'),('XNOR','Y=¬(A⊕B). Salida 1 si A=B.'),('Burbuja','Círculo a la salida indica complemento lógico.'),('Truth table','NOT: 0→1, 1→0. XNOR: 00,11→1; 01,10→0.')]},
{'title':'Tabla de verdad','frame':'EP143_02_C.png','rows':[('Función','f:Bⁿ→B; tabla con 2ⁿ filas.'),('Ejemplo','f=AB+C. ABC: 001,011,101,110,111 → 1.'),('XOR','A⊕B=A¬B+¬AB. XNOR=¬(A⊕B).'),('Equivalencia','Iguales para cada entrada, aunque difiera la expresión.')]},
{'title':'Leyes y dualidad','frame':'EP144_01_C.png','rows':[('Conmutativa/asociativa','Válidas en + y ·.'),('Distributiva','A(B+C)=AB+AC; A+BC=(A+B)(A+C).'),('De Morgan','¬(A+B)=¬A¬B; ¬(AB)=¬A+¬B.'),('Absorción','A+AB=A; A(A+B)=A, duales.')]},
{'title':'Simplificación','frame':'EP144_04_C.png','rows':[('Ejemplo','AB+A¬B=A(B+¬B)=A.'),('Expansión','(A+C)(B+C)=AB+AC+BC+C=AB+C.'),('Verificar','Comparar tabla completa o identidad válida.'),('Aplicación','Menos operaciones lógicas no garantiza por sí solo menor retardo físico.')]},
]}
