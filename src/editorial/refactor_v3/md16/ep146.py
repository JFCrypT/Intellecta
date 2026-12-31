from gate_geometry import *
class EP146(Logic):
 ep='EP146';sub='NAND Y NOR: COMPLETITUD FUNCIONAL'
 def live(self,kind):
  sym,ins,out=gate_symbol(kind,0,1.6,1.45)
  self.play(Create(sym),run_time=.6)
  aa=Lb('A',ins[0][0]-.4,ins[0][1]+.57,29,M);bb=Lb('B',ins[1][0]-.4,ins[1][1]-.57,29,M);yy=Lb('Y',out[0]+.35,out[1]+.58,29,M)
  vi=[Lb('0',p[0]-.4,p[1],43,W)for p in ins];vo=Lb(str(gate_value(kind,0,0)),out[0]+.5,out[1],44,A)
  self.add(aa,bb,yy,*vi,vo)
  rows=[['A','B','Y']]+[[a,b,gate_value(kind,a,b)]for a,b in product((0,1),repeat=2)];g,cs=table_grid(rows,[1.1,1.1,1.4],cy=-2.0,rh=.58);self.add(g)
  note=line('Entradas → salida',-4.1,34,A);self.add(note)
  for i,(a,b) in enumerate(product((0,1),repeat=2),1):
   v=gate_value(kind,a,b);self.play(*[Transform(t,Lb(str(q),p[0]-.4,p[1],43,W))for t,q,p in zip(vi,[a,b],ins)],cs[i,2][0].animate.set_fill(A,.34),run_time=.25)
   dots=[Dot(p,radius=.10,color=C if inp else M)for p,inp in zip(ins,[a,b])];self.add(*dots)
   self.play(*[d.animate.move_to([-.55,p[1],0])for d,p in zip(dots,ins)],run_time=.35);self.remove(*dots)
   d=Dot([.8,1.6,0],radius=.10,color=C if v else M);self.add(d)
   self.play(d.animate.move_to(out),Transform(vo,Lb(str(v),out[0]+.5,out[1],44,A)),Transform(note,line(f'{a}{b} → {v}',-4.1,37,A)),run_time=.40);self.remove(d)
   self.wait(.48)
 def primitives(self,kind):
  g,p,out=tied(kind,-.4,2.45,1.12)
  self.play(Create(g),run_time=.65);self.add(Lb('¬A',out[0]+.6,out[1],36,A),line(f'NOT = {kind}(A,A)',.92,35,C))
  other='AND' if kind=='NAND'else 'OR';alt='OR' if kind=='NAND'else 'AND'
  g1,i1,o1=gate_symbol(kind,-1.9,-.9,.68);g2,p2,o2=tied(kind,1.6,-.9,.68,inputname='')
  j=p2+LEFT*.1
  w=wire(o1,j,p2)
  self.play(Create(VGroup(g1,g2,w,names(g1,i1,o1,outname='t'))),run_time=.75);self.add(Lb(other,o2[0]+.4,o2[1],26,A),line(f't={kind}(A,B); {other}={kind}(t,t)',-2.05,32,W))
  a1,p1,o1=tied(kind,-2.0,-3.32,.50,'A');b1,pb,ob=tied(kind,-2.0,-4.75,.50,'B');g3,i3,o3=gate_symbol(kind,1.7,-4.05,.65)
  net=VGroup(a1,b1,g3,wire(o1,[.1,o1[1],0],[.1,i3[0][1],0],i3[0]),wire(ob,[.1,ob[1],0],[.1,i3[1][1],0],i3[1]),Lb(alt,o3[0]+.4,o3[1],26,A))
  self.play(Create(net),run_time=.8)
  self.add(line(f'{alt}={kind}({kind}(A,A),{kind}(B,B))',-5.75,30,C));self.wait(3.7)
 def network(self):
  g1,i1,o1=gate_symbol('NAND',-1.65,1.5,.83);g2,i2,o2=gate_symbol('NAND',-1.65,-1.35,.83);g3,i3,o3=gate_symbol('NAND',2.00,.1,.75)
  pA=np.array([-3.75,i1[0][1],0]);pB=np.array([-3.75,i1[1][1],0]);pC=np.array([-3.75,-1.35,0]);j=np.array([-3.16,-1.35,0])
  ww=VGroup(wire(pA,i1[0]),wire(pB,i1[1]),wire(pC,j),wire(j,[j[0],i2[0][1],0],i2[0]),wire(j,[j[0],i2[1][1],0],i2[1]),Dot(j,color=C,radius=.07),wire(o1,[.22,o1[1],0],[.22,i3[0][1],0],i3[0]),wire(o2,[.22,o2[1],0],[.22,i3[1][1],0],i3[1]))
  self.play(Create(VGroup(g1,g2,g3,ww)),run_time=.85)
  self.add(Lb('A',-3.9,pA[1]+.32,25,W),Lb('B',-3.9,pB[1]-.32,25,W),Lb('C',-3.9,-1.77,25,W),Lb('Y',3.65,.1,31,A),Lb('¬(AB)',-.14,2.08,24,A),Lb('¬C',-.11,-1.87,24,A))
  note=line('Y=NAND(NAND(A,B),NAND(C,C))',-2.85,31,W);self.add(note)
  test=line('C alimenta las dos entradas.',-3.65,30,M);self.add(test)
  for a,b,c in BITS:
   q=gate_value('NAND',a,b);r=gate_value('NAND',c,c);z=gate_value('NAND',q,r)
   self.play(Transform(test,line(f'{a}{b}{c} → {z}',-3.65,40,A)),run_time=.20)
   ds=[Dot(v,radius=.11,color=C if val else M)for v,val in [(pA,a),(pB,b),(pC,c),(o1,q),(o2,r),(o3,z)]]
   self.add(*ds);self.wait(.37);self.remove(*ds)
  self.add(line('Por De Morgan, Y = AB + C',-4.75,43,C));self.wait(2.1)
 def construct(self):
  self.start()
  a,ins,out=gate_symbol('NAND',-1.9,1.1,1.05);b,i,o=gate_symbol('NOR',1.9,1.1,1.05)
  self.cut(title('¿Una sola clase de compuerta','puede construir toda función lógica?'),line('NAND · NOR',3.65,55,A),a,b,Lb('NAND',-1.9,-.35,35,C),Lb('NOR',1.9,-.35,35,C),line('AND, OR y NOT a partir de una sola operación.',-2.6,34,W),line('Mirá sus símbolos y cómo cambia la salida.',-4.3,30,M));self.wait(2.6)
  self.cut(title('NAND = NOT de AND','Solo produce cero si A=B=1'),line('Y = ¬(AB)',3.9,51,C));self.live('NAND');self.wait(1.2)
  self.cut(title('NOR = NOT de OR','Solo produce uno si A=B=0'),line('Y = ¬(A+B)',3.9,51,C));self.live('NOR');self.wait(1.2)
  self.cut(title('Regancho: unir las entradas','Cada NAND permite generar NOT, AND y OR'));self.primitives('NAND')
  self.cut(title('Y también con NOR','NOT, OR y AND → completitud funcional'));self.primitives('NOR')
  self.cut(title('Una red de tres NAND','Construir Y=AB+C con un solo tipo'));self.network()
  self.cut(title('Reconocé los símbolos','El círculo en salida significa inversión'))
  forms=['Y=AB','Y=A+B','Y=A⊕B','Y=¬(AB)','Y=¬(A+B)']
  for i,(kind,form)in enumerate(zip(['AND','OR','XOR','NAND','NOR'],forms)):
   y=3.3-i*1.55;g,ins,out=gate_symbol(kind,-1.55,y,.76)
   self.play(Create(g),FadeIn(names(g,ins,out)),FadeIn(Lb(kind,1.95,y+.30,31,C)),FadeIn(Lb(form,1.95,y-.32,29,W,maxw=3.4)),run_time=.47)
  self.add(line('NAND y NOR: funciones distintas, ambas universales.',-5.55,31,A));self.wait(2.8);self.close()
