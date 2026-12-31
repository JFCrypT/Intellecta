from manim import *
import numpy as np
config.frame_width=9;config.frame_height=16;config.background_color="#071A28"
BG="#071A28";C="#35E4DE";A="#FFC66D";FG="#F5F8FA";M="#9CB8C6";G="#9DEB75";P="#F687BE";E="#315568";PN="#102B3B"
def T(s,size=36,col=FG,w=7.85,font="DejaVu Sans"):
 o=Text(str(s),font=font,font_size=size,color=col,line_spacing=.9)
 if o.width>w:o.scale_to_fit_width(w)
 return o
def title(a,b):return VGroup(T(a,50),T(b,44,C)).arrange(DOWN,buff=.1).move_to([0,6.2,0])
def block(lines,y=-4.5,size=35,col=FG):
 return VGroup(*[T(i,size,col)for i in lines]).arrange(DOWN,buff=.2).move_to([0,y,0])
def box(s,x,y,w=6.8,h=.82,col=C,size=35):
 r=RoundedRectangle(width=w,height=h,corner_radius=.15,stroke_width=2.5,stroke_color=col,fill_color=PN,fill_opacity=1).move_to([x,y,0]);return VGroup(r,T(s,size,FG,w-.12).move_to(r))
def head(s,ep,a,b):
 s.add(T("INTELLECTA",22,M).move_to([-2.9,7.38,0]),T(ep,22,M,w=3.1).move_to([2.6,7.38,0]));h=title(a,b);s.add(h);return h
def swap(s,h,r,a,b):
 nh=title(a,b);s.play(FadeOut(h),FadeOut(r),run_time=.18);s.play(FadeIn(nh),run_time=.2);return nh
def labels(s,lines,y=-4.5,size=35,col=FG):
 b=block(lines,y,size,col);s.play(FadeIn(b,shift=UP*.16),run_time=.40);return b
def arrow(a,b,col=A):return Arrow(a,b,buff=.03,color=col,stroke_width=3,tip_length=.17)
def cards(s,strings,y=3.2,step=1.25):
 r=VGroup(*[box(x,0,y-i*step,7.65,.95,[C,A,G,P][i%4],35)for i,x in enumerate(strings)])
 s.play(LaggedStart(*[FadeIn(x,shift=UP*.2)for x in r],lag_ratio=.35),run_time=1.15);return r
def code(s,lines,y=1.3,size=31,w=7.7):
 rows=VGroup(*[T(i.lstrip(),size,C if i.strip().startswith('#') else FG,50,"DejaVu Sans Mono")for i in lines]).arrange(DOWN,aligned_edge=LEFT,buff=.15)
 unit=T("M",size,FG,50,"DejaVu Sans Mono").width*1.15
 for row,line in zip(rows,lines):row.shift(RIGHT*unit*(len(line)-len(line.lstrip())))
 if rows.width>w-.55:rows.scale_to_fit_width(w-.55)
 rows.move_to([0,y,0])
 bg=RoundedRectangle(width=w,height=rows.height+.65,corner_radius=.16,stroke_color=E,fill_color=PN,fill_opacity=1).move_to(rows)
 s.play(FadeIn(bg),run_time=.22);s.play(LaggedStart(*[FadeIn(z,shift=RIGHT*.07)for z in rows],lag_ratio=.07),run_time=1.1)
 return VGroup(bg,rows)
def numbers(vals,y,col=C):
 return VGroup(*[box(z,-2.7+i*1.8,y,1.35,.91,col,40)for i,z in enumerate(vals)])
class EP067(Scene):
 def construct(self):
  h=head(self,"EP067 • CPU/GPU","¿Por qué una GPU puede","hacer muchas sumas a la vez?")
  aa=numbers([1,2,3,4],3.4);bb=numbers([10,20,30,40],1.8,M);cc=numbers([11,22,33,44],-.35,A)
  self.add(aa,bb);r=VGroup(aa,bb,cc)
  ar=VGroup(*[arrow(b.get_bottom(),c.get_top())for b,c in zip(bb,cc)]);r.add(ar)
  self.play(*[GrowArrow(z)for z in ar],run_time=.5);self.play(*[FadeIn(z,shift=UP*.25)for z in cc],run_time=.6)
  a=labels(self,["cᵢ = aᵢ + bᵢ","Cada posición es independiente.","Ejemplo conceptual: [11,22,33,44]."],-3.7,38,A);self.wait(1.1)
  h=swap(self,h,VGroup(r,a),"CPU y GPU","objetivos diferentes")
  r=VGroup()
  for x,lab,col,n in [(-2,"CPU",A,2),(2,"GPU",C,6)]:
   rec=RoundedRectangle(width=3.65,height=4.2,corner_radius=.18,color=col,stroke_width=3).move_to([x,1.15,0]);txt=T(lab,41,col).next_to(rec,UP,buff=.18)
   sq=2.9/n;cells=VGroup(*[Square(side_length=sq*.82,color=col,fill_color=col,fill_opacity=.74).move_to([x+(a-(n-1)/2)*sq,1.15+(b-(n-1)/2)*sq,0])for a in range(n)for b in range(n)])
   self.play(Create(rec),FadeIn(txt),LaggedStart(*[FadeIn(z)for z in cells],lag_ratio=.015),run_time=.9);r.add(rec,txt,cells)
  a=labels(self,["CPU: generalista, busca baja latencia.","GPU: busca alto rendimiento paralelo.","Esquema conceptual: no cuenta núcleos."],-3.8,35);self.wait(1.2)
  h=swap(self,h,VGroup(r,a),"CUDA organiza trabajo","en grillas, bloques e hilos")
  r=VGroup()
  for j,(x,y)in enumerate([(-1.95,3.2),(1.95,3.2),(-1.95,.1),(1.95,.1)]):
   rec=RoundedRectangle(width=3.6,height=2.65,corner_radius=.15,color=G if j==3 else E,stroke_width=3).move_to([x,y,0]);lab=T(f"Bloque {j}",32,C).move_to([x,y+.92,0]);r.add(rec,lab)
   cells=VGroup(*[Square(.56,color=C,fill_color=C,fill_opacity=.75 if j==3 else .25).move_to([x+(a-1.5)*.75,y-.25+(b-.5)*.7,0])for a in range(4)for b in range(2)])
   self.play(Create(rec),FadeIn(lab),FadeIn(cells),run_time=.4);r.add(cells)
  a=labels(self,["4 bloques × 8 hilos = 32 hilos lógicos.","No son 32 núcleos físicos.","Warp NVIDIA: 32 hilos del mismo bloque."],-3.8,35,A);self.wait(1.1)
  h=swap(self,h,VGroup(r,a),"Cada hilo tiene","un índice global")
  r=VGroup()
  for j,y in enumerate([3,1]):
   lab=T(f"Bloque {j}",33,M).move_to([0,y+.7,0]);row=numbers([4*j+k for k in range(4)],y,A if j==1 else C);r.add(lab,row);self.play(FadeIn(lab),LaggedStart(*[FadeIn(z)for z in row],lag_ratio=.13),run_time=.65)
  self.play(r[3][2][0].animate.set_fill("#305B41",1).set_stroke(G,5),run_time=.4)
  a=labels(self,["i = bₓBₓ + tₓ","B=4, bloque 1, hilo 2 → i=6."],-2.7,41,A);self.wait(1.5)
  h=swap(self,h,VGroup(r,a),"Host y dispositivo","en una GPU discreta")
  rs=VGroup(*[box(z,0,y,7.3,.92,col,37)for z,y,col in [("CPU / RAM: arrays NumPy",3.7,A),("H → D: copiar hacia VRAM",2.2,M),("GPU / VRAM: kernel",.7,C),("D → H: recuperar si hace falta",- .8,M)]])
  rr=VGroup(rs)
  self.play(FadeIn(rs[0]),run_time=.35)
  for aa,bb in zip(rs,rs[1:]):ar=arrow(aa.get_bottom(),bb.get_top());rr.add(ar);self.play(GrowArrow(ar),FadeIn(bb),run_time=.48)
  a=labels(self,["Elegir según el trabajo.","Medir cómputo, memoria y transferencias.","No hay ganador universal."],-4,36);self.wait(1.8)
class EP068(Scene):
 def construct(self):
  h=head(self,"EP068 • PYTHON GPU","¿Podés pasar un cálculo","de NumPy a una GPU?")
  aa=numbers([1,2,3,4],3.5,A);bb=numbers([10,20,30,40],2.2,M);self.add(aa,bb);mem=box("GPU · CuPy",0,.55,6.8,.9,C,36);self.add(mem)
  d=Dot([0,1.7,0],color=A,radius=.14);self.add(d);self.play(d.animate.move_to(mem.get_top()),run_time=.48);self.remove(d)
  cc=numbers([11,22,33,44],-1.2,G);self.play(LaggedStart(*[FadeIn(z,shift=DOWN*.2)for z in cc],lag_ratio=.13),run_time=.7)
  a=labels(self,["cp.asarray: copiar al dispositivo","ag + bg: operar sobre GPU","cp.asnumpy: recuperar a RAM"],-4,35,A);self.wait(1.2)
  h=swap(self,h,VGroup(aa,bb,mem,cc,a),"Prepará el entorno","ejemplo Linux CUDA 12")
  r=code(self,['nvidia-smi','python -m venv gpu_env','source gpu_env/bin/activate','pip install "cupy-cuda12x[ctk]"','pip install "numba-cuda[cu12]"'],1.7,33)
  a=labels(self,["Requiere GPU NVIDIA y driver compatibles.","No mezclar variantes CuPy.","Consultar CUDA 12/13 y documentación."],-3.7,34);self.wait(1.3)
  h=swap(self,h,VGroup(r,a),"Mismo cálculo","dos bibliotecas")
  r=code(self,["import numpy as np","import cupy as cp","a = np.array([1,2,3,4])","b = np.array([10,20,30,40])","c_cpu = a+b","ag = cp.asarray(a)","bg = cp.asarray(b)","c_gpu = ag+bg","print(cp.asnumpy(c_gpu))"],1.6,30)
  a=labels(self,["Salida esperada: [11,22,33,44]","Conservar resultados intermedios en GPU."],-4.25,36,A);self.wait(1.35)
  h=swap(self,h,VGroup(r,a),"Creá tu propio kernel","cada hilo una posición")
  r=code(self,["from numba import cuda","@cuda.jit","def sumar(a,b,c):","    i = cuda.grid(1)","    if i < a.size:","        c[i] = a[i]+b[i]"],2.4,33)
  cc=numbers([0,1,2,3],-1.45,C);self.play(FadeIn(cc),run_time=.4);r.add(cc)
  a=labels(self,["i < N: escribir una posición distinta.","i ≥ N: no leer ni escribir."],-4.1,35);self.wait(1.4)
  h=swap(self,h,VGroup(r,a),"Lanzá los hilos","1000 elementos, B=256")
  groups=VGroup()
  for i,y in enumerate([3.85,2.55,1.25,-.05]):
   rec=box(f"Bloque {i} · 256 hilos",0,y,7.4,.82,C if i<3 else A,33);groups.add(rec);self.play(FadeIn(rec,shift=RIGHT*.25),run_time=.33)
  a=labels(self,["G=(N+B−1)//B = 4","4×256=1024 hilos lógicos; 24 protegidos.","sumar[G,B](ag,bg,cg)"],-3.4,37,A);self.wait(1.4)
  h=swap(self,h,VGroup(groups,a),"Preparar datos","y validar en CPU")
  r=code(self,["a = np.arange(1000,","              dtype=np.float32)","b = a.copy()","ag = cuda.to_device(a)","bg = cuda.to_device(b)","cg = cuda.device_array_like(ag)","B=256; G=(a.size+B-1)//B","sumar[G,B](ag,bg,cg)","resultado = cg.copy_to_host()","esperado = a+b"],1.6,28)
  a=labels(self,["Salida esperada: [0.,2.,4.,6.]","Prueba previa: simulador CUDA en CPU.","No significa medición de GPU física."],-4.25,34);self.wait(1.2)
  h=swap(self,h,VGroup(r,a),"Comprobar cada entrada","CPU es la referencia")
  r=code(self,["np.testing.assert_allclose(","    resultado, esperado,","    rtol=1e-5, atol=1e-6,","    equal_nan=False)"],2,31)
  a=labels(self,["|c_GPU−c_CPU| ≤ atol+rtol·|c_CPU|","Para entradas finitas; CPU referencia.","No confundir corrección con velocidad."],-3.55,35,A);self.wait(1.7)
class EP069(Scene):
 def construct(self):
  h=head(self,"EP069 • BENCHMARK","¿Cuándo gana una GPU","y cuándo pierde?")
  def bars(data,unit):
   r=VGroup()
   for j,(lab,v,col)in enumerate(data):
    y=3.2-j*2.3;bg=Rectangle(width=7.1,height=.8,color=E,fill_color=PN,fill_opacity=1).move_to([0,y,0]);bb=Rectangle(width=7.1*v/max(z[1]for z in data),height=.72,stroke_width=0,fill_color=col,fill_opacity=1).move_to([-3.55+3.55*v/max(z[1]for z in data),y,0])
    name=T(lab,37,col).next_to(bg,UP,buff=.15);val=T(f'{v:g} {unit}'.replace('.',','),37,col).next_to(bg,DOWN,buff=.18)
    self.add(bg,name);self.play(GrowFromEdge(bb,LEFT),FadeIn(val),run_time=.65);r.add(bg,bb,name,val)
   return r
  r=bars([("NumPy / CPU",16,A),("CuPy / V100",.3,C)],"ms")
  a=labels(self,["465×465, complex128 · Lykov et al. SC21","Autores ≈50×; 16/0,3≈53,3×.","Mediciones externas de operación, no propias."],-3.9,34,A);self.wait(1.8)
  h=swap(self,h,VGroup(r,a),"En matrices pequeñas","el ganador puede cambiar")
  r=bars([("NumPy / CPU",5.8,A),("PyTorch / GPU",27,C)],"µs")
  a=labels(self,["10×10 · mismo artículo","5,8/27≈0,21; CPU gana aquí.","Backend GPU distinto: no es curva CuPy."],-3.9,35,A);self.wait(1.7)
  h=swap(self,h,VGroup(r,a),"¿Qué cálculo comparten?","Producto matricial 2×2")
  aa=np.array([[1,2],[3,4]]);bb=np.array([[5,6],[7,8]]);cc=aa@bb
  mat=VGroup()
  for i,(matr,x,l)in enumerate([(aa,-2.7,"A"),(bb,0,"B"),(cc,2.7,"C")]):
   z=VGroup(*[box(v,x+(j-.5)*.92,2.65-k*.95,.84,.84,C if i<2 else G,38)for k,row in enumerate(matr)for j,v in enumerate(row)]);lab=T(l,39,A if i==2 else C).move_to([x,3.65,0])
   mat.add(z,lab);self.play(FadeIn(lab),FadeIn(z),run_time=.4)
  ops=VGroup(T("×",40,FG).move_to([-1.35,2.15,0]),T("=",40,FG).move_to([1.35,2.15,0]));self.add(ops);mat.add(ops)
  self.play(mat[0][0][0].animate.set_stroke(A,4),mat[0][1][0].animate.set_stroke(A,4),mat[2][0][0].animate.set_stroke(A,4),mat[2][2][0].animate.set_stroke(A,4),mat[4][0][0].animate.set_stroke(A,4),run_time=.65)
  a=labels(self,["C₀₀=1·5+2·7=19","Cᵢⱼ=Σₖ Aᵢₖ Bₖⱼ","Algoritmo clásico: O(n³)."],-3.6,40);self.wait(1.4)
  h=swap(self,h,VGroup(mat,a),"Para comparar con justicia","mismo cálculo y precisión")
  r=code(self,["import os, numpy as np",'os.environ["CUPY_TF32"]="0"',"import cupy as cp","rng = np.random.default_rng(7)","n=2048","A=rng.random((n,n),dtype=np.float32)","B=rng.random((n,n),dtype=np.float32)","C_cpu=A@B","Ag=cp.asarray(A); Bg=cp.asarray(B)","C_gpu=Ag@Bg"],1.65,28)
  a=labels(self,["FP32 en ambas rutas; TF32 desactivado.","NumPy y CuPy optimizados.","No usar bucles Python como base artificial."],-4.3,33);self.wait(1.4)
  h=swap(self,h,VGroup(r,a),"GPU puede ser asíncrona","sincronizá el cronómetro")
  r=code(self,["from time import perf_counter","from statistics import median","stream=cp.cuda.get_current_stream()","sync=stream.synchronize","Ag@Bg; sync()  # calentamiento","tiempos=[]","for _ in range(7):","    sync(); t0=perf_counter()","    C_gpu=Ag@Bg; sync()","    tiempos.append(perf_counter()-t0)","t_gpu=median(tiempos)"],1.65,28)
  a=labels(self,["Tiempo de pared; datos residentes.","Incluye lanzamiento y espera.","No incluye copia inicial/final."],-4.3,36,A);self.wait(1.4)
  h=swap(self,h,VGroup(r,a),"La operación no es","todo el tiempo de ejecución")
  r=cards(self,["H → D: transferencia inicial","Cálculo: datos residentes","D → H: recuperar resultado","Otros costos"],3.65,1.18)
  a=labels(self,["t_total=t_H→D+t_cálculo+t_D→H+t_otros","Solo si fases secuenciales sin solapamiento.","Con concurrencia, medir total de pared."],-3.8,34);self.wait(1.5)
  h=swap(self,h,VGroup(r,a),"Repetí el benchmark","y verificá el resultado")
  r=code(self,["# CPU: warm-up y 7 repeticiones","t_cpu=median(tiempos_cpu)","np.testing.assert_allclose(","    cp.asnumpy(C_gpu),C_cpu,","    rtol=2e-4,atol=1e-3,","    equal_nan=False)","S=t_cpu/t_gpu"],2.0,30)
  a=labels(self,["n = 128, 512, 1024, 2048","S>1: GPU más rápida en esa medición.","Solo medir si hay GPU física.","Sin aceleración universal."],-4.25,34,A);self.wait(1.7)
