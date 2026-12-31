from src.automata import *
def cover(ep):return VGroup(label({'EP151':'PAR  ↔  IMPAR','EP152':'UN SÍMBOLO, VARIOS CAMINOS','EP153':'ESTADO  vs  TRANSICIÓN'}[ep],0,1.45,43,CYAN),label(EPISODES[ep]['question'],0,-2.6,30,AMBER))
EPISODES={
'EP151':{'title':'Autómata finito determinista (AFD)','hook':'¿Cómo decide una máquina con solo dos estados si una cadena es válida?','question':'¿Cómo procesa y acepta una cadena un AFD?','rehook':'Un AFD no necesita memorizar toda la cadena.','scenes':[
('Definición formal','Estados finitos, alfabeto, transición, inicio y finales.','M=(Q,Σ,δ,q₀,F); δ:Q×Σ→Q','δ es total y unívoca. La aceptación se\ndecide después de leer toda la cadena.',lambda s:parity(s,'1011')),
('Paridad de unos','Q={P,I}; Σ={0,1}; inicio P; F={P}.','δ(P,0)=P; δ(P,1)=I','δ(I,0)=I; δ(I,1)=P.\nLeer 0 conserva; leer 1 cambia paridad.',lambda s:parity(s,'101')),
('Cadena aceptada','101 contiene dos unos.','P→I→I→P','El estado final P está en F.\nε también es aceptada: cero unos es par.',lambda s:parity(s,'101')),
('Cadena rechazada','1011 contiene tres unos.','P→I→I→P→I','El estado final I no está en F.\nTener un prefijo aceptado no basta.',lambda s:parity(s,'1011')),
('Tabla de transición','Cada par estado/símbolo tiene destino único.','P: 0→P,1→I; I: 0→I,1→P','El diagrama y la tabla son equivalentes.\nPermite reconocer un lenguaje regular.',lambda s:steps(s,['P,0 → P','P,1 → I','I,0 → I','I,1 → P']))]},
'EP152':{'title':'Autómata finito no determinista (AFN)','hook':'¿Qué ocurre si la máquina puede seguir dos caminos a la vez?','question':'¿Cómo acepta una cadena un AFN?','rehook':'No hace falta que todos los caminos acepten: basta uno.','scenes':[
('Transición a conjuntos','Modelo sin transiciones ε en este ejemplo.','δ:Q×Σ→𝒫(Q)','Puede haber cero, uno o varios destinos.\nEl conjunto vacío representa ninguna rama.',lambda s:nfa(s,'1001')),
('Reconocer sufijo 01','q0 bucle 0,1; q0→q1 con 0; q1→q2 con 1.','L={w01:w∈{0,1}*}','Solo q2 es final. q2 no tiene salidas.\nEl AFN adivina dónde empieza el sufijo.',lambda s:nfa(s,'1001')),
('Aceptación existencial','Procesar 1001: q2 queda activo al final.','Aceptar si Sfinal∩F≠∅','Otras ramas pueden terminar sin éxito.\nLa palabra se acepta por una rama válida.',lambda s:nfa(s,'1001')),
('Rechazo','Procesar 1000: al final q2 no está activo.','Sfinal={q0,q1}; F={q2}','Ninguna rama finaliza en F.\nNo alcanza visitar un estado final antes del fin.',lambda s:nfa(s,'1000')),
('Conversión AFN→AFD','Cada estado determinista representa un conjunto.','δD(S,a)=⋃q∈S δ(q,a)','S inicial={q0}; finales: conjuntos con q2.\nHasta 2^|Q| subconjuntos; aquí 3 alcanzables.',subset)]},
'EP153':{'title':'Máquinas de Mealy y Moore','hook':'¿La salida depende del estado o también de lo que acaba de entrar?','question':'¿Qué diferencia Mealy de Moore?','rehook':'La misma función de paridad puede generar salidas con convenciones temporales distintas.','scenes':[
('Estado y salida','Transductor con entrada y salida.','δ:Q×Σ→Q; Γ alfabeto de salida','No es necesariamente un reconocedor.\nProduce salida a medida que procesa entrada.',lambda s:steps(s,['Estado actual q','Entrada x','δ(q,x) → nuevo estado','λ → símbolo de salida'])),
('Moore','Salida asociada al estado.','λ:Q→Γ','P tiene salida 0; I tiene salida 1.\nMostramos la salida inicial y las posteriores.',lambda s:parity(s,'1011','moore')),
('Mealy','Salida asociada a transición.','λ:Q×Σ→Γ','Etiquetas entrada/salida. En este\nejemplo y=paridad tras leer el símbolo.',lambda s:parity(s,'1011','mealy')),
('Comparar secuencias','Entrada 1011.','Mealy: 1101; Moore: 01101','Moore añade el valor inicial 0.\nTras cada símbolo coincide en este diseño.',machines_compare),
('Cuándo usar cada modelo','Estado exclusivo versus estado+entrada.','Moore: y=λ(q); Mealy: y=λ(q,x)','La elección depende de requisitos de salida.\nEl tiempo físico depende de la implementación.',lambda s:steps(s,['Moore: salida por estado','Mealy: salida por transición','Alinear convenciones de muestreo','Ambas modelan sistemas secuenciales']))]}}
CHEAT={'id':'CS054','title':'Autómatas finitos y máquinas con salida','plates':[
{'title':'AFD','frame':'EP151_03_C.png','rows':[('Formal','M=(Q,Σ,δ,q₀,F); δ:Q×Σ→Q total, única.'),('Aceptación','δ*(q₀,w)∈F tras consumir toda w.'),('Paridad','P inicio/final, I impar; 0 conserva, 1 alterna.'),('Ejemplo','101 acepta; 1011 rechaza; ε acepta.')]},
{'title':'AFN','frame':'EP152_03_C.png','rows':[('Transición','δ:Q×Σ→𝒫(Q) sin ε; otros modelos incluyen ε.'),('Aceptación','Existe trayectoria que termina en F, equival. Sfinal∩F≠∅.'),('Sufijo 01','q0 bucle 0,1; q0→q1 con 0; q1→q2 con 1; F={q2}.'),('Prueba','1001 acepta, 1000 rechaza.')]},
{'title':'Construcción por subconjuntos','frame':'EP152_05_C.png','rows':[('AFD equivalente','Estados S⊆Q; inicio {q₀}; finales si S∩F≠∅.'),('Transición','δD(S,a)=⋃q∈S δ(q,a); usar cierre-ε si corresponde.'),('Cota','Hasta 2^|Q| estados; no todos deben alcanzarse.'),('Poder','AFD y AFN reconocen exactamente lenguajes regulares.')]},
{'title':'Mealy y Moore','frame':'EP153_04_C.png','rows':[('Moore','λ:Q→Γ; salida depende del estado.'),('Mealy','λ:Q×Σ→Γ; salida depende de estado y entrada.'),('Ejemplo','Paridad, entrada 1011: Mealy 1101; Moore 01101 contando salida inicial.'),('Tiempo','Distinguir modelo abstracto de implementación electrónica.')]},
]}
