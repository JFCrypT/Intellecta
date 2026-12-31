from src.languages import *
import re
ab=lambda w:bool(re.fullmatch('a*b*',w))
eq=lambda w:bool(re.fullmatch('a*b*',w)) and w.count('a')==w.count('b')
def cover(ep):return VGroup(label({'EP148':'Σ* ≠ Σ⁺','EP149':'(ab)*','EP150':'aⁿbⁿ: ¿REGULAR?'}[ep],0,1.45,48,CYAN),label(EPISODES[ep]['question'],0,-2.6,31,AMBER))
EPISODES={
'EP148':{'title':'Alfabetos, cadenas y lenguajes','hook':'¿Cómo se construyen infinitas palabras con solo dos símbolos?','question':'¿Qué distingue alfabeto, cadena y lenguaje?','rehook':'La cadena vacía no es un conjunto vacío ni un espacio.','scenes':[
('Alfabeto finito','Σ={a,b} tiene dos símbolos.','Σ ≠ ∅; |Σ|=2','Cadena: secuencia finita de símbolos.\nLa longitud cuenta símbolos, no bytes.',lambda s:tokens(s,['a','b','ab','baa'],lambda w:True)),
('Cadena vacía','ε contiene cero símbolos.','|ε|=0; Σ⁰={ε}','∅ no tiene elementos; {ε} sí tiene uno.\nUn espacio es un símbolo si pertenece a Σ.',lambda s:steps(s,['ε · longitud 0','{ε} · cardinal 1','∅ · cardinal 0','" " · longitud 1 si espacio∈Σ'])),
('Potencias del alfabeto','Σᵏ contiene todas las cadenas de longitud k.','|Σᵏ|=|Σ|ᵏ','Con Σ={a,b}, Σ²={aa,ab,ba,bb}.\nEl árbol genera todas las combinaciones.',tree),
('Concatenación','Juntar u=ab y v=baa conservando orden.','uv=abbaa; |uv|=|u|+|v|','uε=εu=u. En general uv≠vu.\nLa concatenación es asociativa.',concat),
('Lenguajes','Conjunto de cadenas sobre Σ.','L⊆Σ*; Σ⁺=Σ*∖{ε}','Σ*=⋃Σᵏ para k≥0.\nUn lenguaje puede ser finito o infinito.',lambda s:steps(s,['Σ⁰={ε}','Σ¹={a,b}','Σ²={aa,ab,ba,bb}','Σ*=unión de todos los niveles']))]},
'EP149':{'title':'Expresiones regulares y clausura de Kleene','hook':'¿Cómo describir miles de cadenas con una sola expresión?','question':'¿Qué construcciones definen un lenguaje regular?','rehook':'Una estrella acepta incluso cero repeticiones.','scenes':[
('Unión de lenguajes','Símbolos literales y alternativas.','a|b → {a,b}','La unión permite una alternativa.\nConcatenar ab solo acepta la cadena ab.',lambda s:tokens(s,['a','b','ab','ba',''],lambda w:w in ('a','b'))),
('Concatenación','L={a,ab}, M={b}.','LM={ab,abb}','Cada palabra se concatena en el orden indicado.\nNo es el producto cartesiano.',lambda s:concat(s,'ab','b')),
('Estrella de Kleene','Cero o más repeticiones.','L*=⋃Lᵏ; (ab)*={ε,ab,abab,…}','L⁰={ε}. L⁺=⋃Lᵏ, k≥1.\nSi ε∈L, también puede estar en L⁺.',power),
('Expresión a*b*','Cero o más a, luego cero o más b.','a*b* = {aⁱbʲ : i,j≥0}','No exige la misma cantidad de a y b.\nNo permite una a después de una b.',lambda s:tokens(s,['','aaab','aabb','ba','abab'],ab)),
('Operadores y prioridades','Estrella precede concatenación, luego unión.','(a|b)*ab','Cadenas sobre a,b que terminan ab.\nLas extensiones de motores reales pueden no ser regulares.',lambda s:tokens(s,['ab','aab','bab','aba',''],lambda w:w.endswith('ab')))]},
'EP150':{'title':'Lenguajes regulares y lema de bombeo','hook':'¿Puede un autómata finito recordar una cantidad arbitraria de letras?','question':'¿Por qué aⁿbⁿ no es un lenguaje regular?','rehook':'Para refutar regularidad basta demostrar que se rompe cualquier descomposición válida.','scenes':[
('Regular frente a no regular','a*b* no impone igualdad de cantidades.','L={aⁿbⁿ:n≥0}','L exige tantos símbolos b como a.\nUn ejemplo finito no prueba no regularidad.',lambda s:tokens(s,['','ab','aabb','aaab','abab'],eq)),
('Lema de bombeo','Si L regular, existe p≥1.','w=xyz, |w|≥p; |xy|≤p; |y|≥1','Para cada w∈L de longitud ≥p existe\nuna división con xyⁱz∈L para todo i≥0.',lambda s:steps(s,['Existe p','Para toda w∈L, |w|≥p','Existe x,y,z que cumplen condiciones','Para todo i≥0: xyⁱz∈L'])),
('Elegir una palabra','Supongamos L regular y tomemos w=aᵖbᵖ.','|w|=2p ≥ p','Como |xy|≤p, y=aᵏ con k≥1.\nNo importa cuál sea la división válida.',lambda s:pump(s,4,1,2)),
('Bombear hacia abajo','Elegimos i=0 para cualquier división válida.','xz=aᵖ⁻ᵏbᵖ ∉ L','Quedan menos a que b. Contradicción.\nLa ilustración p=4,k=1 es un caso.',lambda s:pump(s,4,2,1)),
('Conclusión lógica','El lema expresa una condición necesaria.','L={aⁿbⁿ:n≥0} no es regular','No se demuestra regularidad solo por\nmostrar una descomposición que bombea.',lambda s:steps(s,['Suposición: L regular','Para todo p elegir w=aᵖbᵖ','Para toda división válida: i=0 falla','Contradicción → L no regular']))]}}
CHEAT={'id':'CS053','title':'Lenguajes formales y expresiones regulares','plates':[
{'title':'Alfabeto, cadena, lenguaje','frame':'EP148_03_C.png','rows':[('Alfabeto','Σ conjunto finito no vacío. |Σᵏ|=|Σ|ᵏ.'),('Vacía','|ε|=0; Σ⁰={ε}, distinto de ∅.'),('Lenguaje','L⊆Σ*; Σ* incluye todas las longitudes; Σ⁺ excluye ε.'),('Concatenación','|uv|=|u|+|v|; ε neutro, asociativa, no conmutativa en general.')]},
{'title':'Operaciones y regex','frame':'EP149_03_C.png','rows':[('Unión/concatenación','L∪M; LM={uv:u∈L,v∈M}.'),('Kleene','L*=⋃Lᵏ (k≥0), L⁺=⋃Lᵏ (k≥1).'),('Prioridad','Estrella, concatenación, unión; paréntesis modifican.'),('Ejemplos','a*b*: aⁱbʲ con i,j≥0. (ab)*: ε,ab,abab,…')]},
{'title':'Lema de bombeo','frame':'EP150_02_C.png','rows':[('Necesario','Si L regular, ∃p≥1, ∀w∈L con |w|≥p, ∃xyz=w.'),('Condiciones','|xy|≤p; |y|>0; ∀i≥0, xyⁱz∈L.'),('Contraejemplo','L={aⁿbⁿ:n≥0}. Elegir w=aᵖbᵖ.'),('Prueba','Toda y=aᵏ, k≥1. i=0 → aᵖ⁻ᵏbᵖ∉L.')]},
{'title':'Regularidad','frame':'EP150_04_C.png','rows':[('Regular','Reconocible por autómata finito; equivalente a expresión regular formal.'),('No regular','aⁿbⁿ requiere igualdad de cantidades sin cota.'),('Advertencia','No probar regularidad por un caso que bombea: lema es necesario, no suficiente.'),('Implementación','Regex de lenguajes de programación pueden incluir extensiones no regulares.')]},
]}
