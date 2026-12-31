from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9CB8C6';E='#315568';PN='#102B3B';G='#9DEB75'
def f(n,b=False,mono=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('Mono' if mono else '')+('-Bold' if b else '')+'.ttf',n)
def tx(s,x,y,n=37,col=W,b=False,w=960,mono=False):
 font=f(n,b,mono)
 while d.textlength(s,font=font)>w:n-=1;font=f(n,b,mono)
 d.text((x,y),s,font=font,fill=col)
def card(y,h,title,lines):
 d.rounded_rectangle((60,y,1020,y+h),radius=18,fill=PN,outline=E,width=2);tx(title,86,y+20,42,C,True,900)
 for i,l in enumerate(lines):tx(l,86,y+80+i*52,37,W,False,900)
def start(n,title,sub):
 global im,d
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx('INTELLECTA',60,35,26,M,True);tx('PROGRAMACIÓN GPU · CS026',550,35,26,M)
 tx(title,60,100,59,W,True);tx(sub,60,185,38,C);d.line((60,245,1020,245),fill=E,width=3)
 tx('CPU Y GPU',60,1290,26,M,True);tx(f'{n}/5',955,1290,26,M)
def end(n):Path('CS026').mkdir(exist_ok=True);im.save(f'CS026/CS026_{n:02}.png',optimize=True)
start(1,'CPU, GPU y modelo CUDA','Elegir el procesador según el trabajo')
card(270,260,'CPU: latencia',['Núcleos generalistas, control y tareas variadas.','Ambas arquitecturas admiten paralelismo.'])
card(550,260,'GPU: rendimiento paralelo',['Muchas operaciones independientes; busca throughput.','No todos los programas aceleran en GPU.'])
card(830,300,'Jerarquía CUDA',['Grid → blocks → threads.','Bloques se asignan a SM; warp NVIDIA: 32 hilos.','Los hilos lógicos no son núcleos físicos.'])
tx('Medir cómputo, memoria y transferencias.',65,1175,38,A,True);end(1)
start(2,'Python con CUDA','NumPy y CuPy')
card(270,260,'Copiar a VRAM',['cp.asarray(a)','Convierte array host a dispositivo.'])
card(550,260,'Calcular',['C=A@B o cᵢ=aᵢ+bᵢ.','Operaciones de arrays, sintaxis similar a NumPy.'])
card(830,300,'Recuperar a RAM',['cp.asnumpy(c)','Mantener resultados intermedios en GPU','evita transferencias innecesarias.'])
tx('GPU NVIDIA compatible + driver + paquetes.',65,1175,36,A,True);end(2)
start(3,'Kernel propio · Numba-CUDA','Índices y dimensiones del lanzamiento')
card(270,260,'Declaración',['@cuda.jit; i=cuda.grid(1)','i = bₓBₓ+tₓ; cada hilo escribe su posición.'])
card(550,260,'Dimensionamiento',['G=ceil(N/B) = (N+B−1)//B','sumar[G,B](ag,bg,cg)'])
card(830,300,'Control de límite',['i<N ⇒ cᵢ=aᵢ+bᵢ. Si i≥N: omitir.','N=1000, B=256 → G=4; 1024 hilos','24 índices sobrantes protegidos.'])
tx('Validar con NumPy y tolerancias explícitas.',65,1175,36,A,True);end(3)
start(4,'Medir rendimiento','Comparar sin sesgos')
card(270,260,'Aceleración',['S=t_CPU/t_GPU. Si S>1 GPU más rápida.','Mismo problema, datos y precisión; BLAS optimizada.'])
card(550,260,'Cronómetro',['Calentar; sincronizar GPU antes y después.','Mediana de 7 repeticiones; tiempo de pared.'])
card(830,300,'Flujo completo',['t_total=t_H→D+t_cálculo+t_D→H+t_otros','Suma solo si etapas secuenciales sin solapamiento.','Medir total directamente; declarar hardware.'])
tx('No usar tiempos de simulador como tiempos GPU.',65,1175,35,A,True);end(4)
start(5,'Preparar entorno CUDA','Ejemplo Linux con CUDA 12')
d.rounded_rectangle((60,270,1020,850),radius=18,fill=PN,outline=E,width=2);tx('Terminal',86,300,42,C,True)
for i,line in enumerate(['nvidia-smi','python -m venv gpu_env','source gpu_env/bin/activate','pip install "cupy-cuda12x[ctk]"','pip install "numba-cuda[cu12]"']):
 tx(line,85,400+i*76,35,W,w=910,mono=True)
card(870,300,'Condiciones',['Driver NVIDIA compatible; elegir versiones 12/13.','No mezclar variantes de CuPy.','Verificar requisitos de documentación oficial.'])
tx('La instalación no prueba disponibilidad física.',65,1205,34,A,True);end(5)
