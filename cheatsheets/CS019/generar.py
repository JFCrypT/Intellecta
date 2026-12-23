"""CS019: Lean 4, láminas originales 1080x1350.
Ejecutar verificar.sh antes de generar. Sin medios alojados en Git.
"""
from pathlib import Path
import sys,json,hashlib,re
from PIL import Image, ImageFont
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from style import *
CS="CS019"; N=7
MONO="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
src=(HERE/"Ejemplos.lean").read_text()
qa=(HERE/"QA_LEAN.txt").read_text()
assert "PASS: controles positivos y negativos" in qa
assert "version 4.37.1" in qa
def pg(t,s,i): return page(CS,t,s,i,N,"MATEMÁTICAS / SOFTWARE")
def paragraph(d,rect,title,body,accent=TEAL,size=32):
    box(d,rect,title,accent)
    x0,y0,x1,y1=rect
    y=wrapped(d,(x0+26,y0+78),body,x1-x0-52,size,FG,False,9)
    assert y<=y1-17,(title,y,y1)
def code(d,rect,title,body,accent=GOLD,size=31,verify=True):
    if verify: assert body in src,body
    box(d,rect,title,accent)
    x0,y0,x1,y1=rect
    f=ImageFont.truetype(MONO,size)
    y=y0+76
    for l in body.splitlines():
        assert d.textlength(l,font=f)<x1-x0-52,(l,rect)
        if l:
            # Token-level color; spaces preserved, no substitutions.
            xx=x0+26
            for token in re.split(r"(\b(?:def|theorem|example|by|rfl|exact|induction|with|zero|succ|rw|intro|simp|sorry|Nat|Prop)\b|#eval|#check|#print)",l):
                if token:
                    color=TEAL if token in {"def","theorem","example","by","induction","with","intro","#eval","#check","#print"} else BLUE if token in {"Nat","Prop"} else GOLD if token in {"rfl","exact","rw","simp","zero","succ","sorry"} else FG
                    d.text((xx,y),token,font=f,fill=color)
                    xx+=d.textlength(token,font=f)
        y+=size+11
    assert y<=y1-12,(title,y,y1)
def save(im,i): return export(im,CS,i,HERE)

im,d=pg("Lean 4: demostrar con código","¿Cómo verifica una computadora una prueba matemática?",1)
paragraph(d,(60,256,1020,531),"Dos capacidades, un lenguaje","Lean combina programación funcional y un asistente de demostración. Permite definir objetos matemáticos, escribir algoritmos y construir pruebas verificables.",size=32)
box(d,(60,551,1020,936),"De la proposición a una prueba comprobada")
def node(rect,title,detail,col):
    d.rounded_rectangle(rect,16,fill=BG,outline=col,width=3)
    x=(rect[0]+rect[2])/2;y=(rect[1]+rect[3])/2
    text(d,(x,y-16),title,30,FG,True,"mm")
    text(d,(x,y+25),detail,24,col,False,"mm")
node((86,649,363,749),"Enunciado","tipo Prop",BLUE)
node((403,649,669,749),"Tácticas","construyen prueba",GOLD)
node((709,649,995,749),"Núcleo","comprueba tipos",TEAL)
arrow(d,(363,699),(403,699),MUTED,3)
arrow(d,(669,699),(709,699),MUTED,3)
text(d,(540,798),"Una proposición es un tipo; su prueba, un término.",31,TEAL,True,"mm")
wrapped(d,(90,839),"El núcleo (kernel) comprueba el término con las reglas lógicas de Lean; las tácticas ayudan a construirlo.",900,30,FG)
paragraph(d,(60,956,1020,1245),"¿Para qué sirve?","Formalización de matemáticas, verificación de algoritmos y sistemas, investigación en lógica y bibliotecas de teoremas reutilizables.",size=32)
save(im,1)

im,d=pg("Programar en Lean","Funciones, tipos y evaluación: igual de importante que probar",2)
code(d,(60,256,1020,603),"Archivo Ejemplos.lean","def cuadrado (n : Nat) : Nat :=\n  n * n\n\n#check cuadrado\n#eval cuadrado 5\n#eval cuadrado 12",size=31)
box(d,(60,623,1020,835),"Salida de Lean")
for j,x in enumerate(["cuadrado (n : Nat) : Nat","25","144"]):
    text(d,(87,692+j*40),x,31,TEAL,True)
paragraph(d,(60,855,1020,1068),"Cómo leer el código","Nat es el tipo de los naturales. La función recibe n y devuelve otro Nat. El comando #check informa el tipo.",size=31)
paragraph(d,(60,1088,1020,1245),"Distinción esencial","#eval calcula; no prueba una afirmación universal.",accent=GOLD,size=28)
save(im,2)

im,d=pg("De calcular a demostrar","Una igualdad concreta frente a una identidad universal",3)
code(d,(60,256,1020,445),"Caso particular: 2 + 3 = 5","theorem dos_mas_tres : 2 + 3 = 5 := by\n  rfl",size=30)
paragraph(d,(60,465,1020,655),"rfl","Cierra una igualdad cuando ambos miembros son definicionalmente iguales: aquí, 2 + 3 se reduce a 5.",size=30)
code(d,(60,675,1020,895),"Identidad para cualquier n natural","theorem suma_cero (n : Nat) :\n    n + 0 = n := by\n  exact Nat.add_zero n",size=31)
paragraph(d,(60,915,1020,1128),"exact","Utiliza la prueba de un resultado ya disponible, Nat.add_zero, para resolver el objetivo n + 0 = n.",size=31)
wrapped(d,(85,1150),"No se enumeran valores de n: queda probada la identidad para todos los naturales.",910,30,TEAL,True)
save(im,3)

im,d=pg("Demostración por inducción","Ejemplo: 0 + n = n, para todo n natural",4)
code(d,(60,256,1020,596),"Prueba completa","theorem cero_suma (n : Nat) :\n    0 + n = n := by\n  induction n with\n  | zero => rfl\n  | succ n ih =>\n    rw [Nat.add_succ, ih]",size=31)
paragraph(d,(60,616,1020,797),"1. Caso base","n = 0: se verifica 0 + 0 = 0, mediante rfl.",size=31)
paragraph(d,(60,817,1020,1030),"2. Paso inductivo","Supone ih: 0 + n = n y debe probar 0 + (n + 1) = n + 1.",size=31)
box(d,(60,1050,1020,1245),"3. Reescritura y cierre")
text(d,(85,1124),"0 + (n + 1) = (0 + n) + 1",32,FG,True)
text(d,(85,1180),"Por ih: (0 + n) + 1 = n + 1",31,TEAL,True)
save(im,4)

im,d=pg("Tácticas y objetivos","La prueba avanza transformando metas en otras más simples",5)
code(d,(60,256,1020,477),"rw: reescribir usando una igualdad","theorem reescritura (a b : Nat)\n    (h : a = b) : a + 1 = b + 1 := by\n  rw [h]",size=30)
paragraph(d,(60,497,1020,670),"Objetivo","Si a = b, reemplazá a por b. La meta se vuelve b + 1 = b + 1.",size=30)
code(d,(60,690,1020,950),"intro y exact: lógica proposicional","theorem conjuncion (P Q : Prop) :\n    P ∧ Q → Q ∧ P := by\n  intro h\n  exact ⟨h.2, h.1⟩",size=30)
paragraph(d,(60,970,1020,1245),"Interpretación","intro incorpora h, una prueba de P y Q. h.1 prueba P; h.2 prueba Q. El constructor del código combina esas pruebas en el orden Q, P.",size=30)
save(im,5)

im,d=pg("¿Qué valida exactamente Lean?","Una prueba incompleta no es una demostración",6)
code(d,(60,256,1020,430),"Inspeccionar las dependencias de una prueba","#print axioms cero_suma",size=32)
box(d,(60,450,1020,630),"Salida real en Lean 4.37.1")
text(d,(86,518),"'cero_suma' does not depend",31,TEAL,True)
text(d,(86,562),"on any axioms",31,TEAL,True)
code(d,(60,650,1020,865),"Control negativo: igualdad falsa","example : 2 + 3 = 6 := by\n  rfl",RED,32,False)
text(d,(86,818),"Lean rechaza la prueba.",28,RED,True)
code(d,(60,885,1020,1090),"sorry = marcador de prueba faltante","theorem incompleta : 2 + 3 = 6 := by\n  sorry",RED,30,False)
text(d,(86,1040),"Advertencia; dependencia sorryAx.",26,RED,True)
wrapped(d,(85,1110),"Un axioma estándar (p. ej., propext) no es un hueco; sorryAx sí. El núcleo valida la derivación, no que el enunciado modele bien el problema real.",910,28,FG)
save(im,6)

im,d=pg("Empezar con Lean y Mathlib","Del código elemental a las matemáticas formalizadas",7)
paragraph(d,(60,256,1020,512),"Mathlib","Biblioteca abierta de matemática formalizada: álgebra, análisis, topología y mucho más. Sus definiciones y lemas pueden reutilizarse en pruebas nuevas.",size=32)
paragraph(d,(60,532,1020,749),"Entorno de trabajo","Instalá Lean 4 y la extensión Lean 4 de VS Code; usá el panel de objetivos para inspeccionar metas e hipótesis.",size=31)
box(d,(60,769,1020,970),"Ejecutar estos ejemplos desde una terminal")
text(d,(86,843),"lean Ejemplos.lean",35,TEAL,True)
text(d,(86,903),"Ejemplos probados con Lean 4.37.1, sin Mathlib.",28,FG)
box(d,(60,990,1020,1245),"Recursos oficiales para continuar")
for j,(a,b) in enumerate([("Lean 4","lean-lang.org"),("Theorem Proving in Lean 4","lean-lang.org/theorem_proving_in_lean4/"),("Mathlib","leanprover-community.github.io")]):
    y=1058+j*56
    text(d,(86,y),a,25,TEAL,True)
    text(d,(460,y),b,24,FG)
save(im,7)

items=[]
for i in range(1,N+1):
    p=HERE/f"{CS}_{i:02d}.png"
    with Image.open(p) as im:
        assert im.mode=="RGB" and im.size==(1080,1350)
        im.verify()
    items.append({"nombre":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size})
(HERE/"MANIFEST_REVISION.json").write_text(json.dumps({"id":CS,"version":"v1.0","archivos":items},ensure_ascii=False,indent=2)+"\n")
print("PASS",N,"PNG verificados")
