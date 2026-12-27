"""Preproducción visual GPU: propuesta, no producción ni publicación.
Mediciones externas publicadas, no ejecutadas por Intellecta.
"""
from pathlib import Path
import sys,json,hashlib,math
from PIL import Image,ImageDraw,ImageFont
import numpy as np
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER,draw_text,content_pixel_change
from cheatsheets import style as cs
D={
'EP067':('CPU Y GPU: PARALELISMO',[
('¿Por qué usar una GPU?','CPU y GPU son procesadores con estrategias de ejecución distintas.',r'\mathrm{CPU}:\ \mathrm{latencia}\qquad\mathrm{GPU}:\ \mathrm{rendimiento}','CPU: tareas variadas y control. GPU: gran cantidad de trabajo paralelo.','arch','Una CPU generalista cuenta con núcleos complejos que optimizan la latencia y ejecutan instrucciones variadas. Una GPU dedica muchos recursos al rendimiento agregado de tareas paralelas. Ambas pueden ejecutar trabajo en paralelo; no son excluyentes.'),
('Paralelismo de datos','Una operación independiente puede aplicarse a muchas posiciones a la vez.',r'c_i=a_i+b_i,\quad i=0,\ldots,N-1','Cada resultado depende solo de a_i y b_i. Ejemplo: suma de vectores.','add','En una suma de vectores, cada posición es independiente. Podemos calcular todas las sumas de manera concurrente. No todo algoritmo permite este tipo de paralelismo.'),
('Modelo de programación CUDA','Un kernel se ejecuta mediante una grilla de bloques compuestos por hilos.',r'\mathrm{grid}\longrightarrow\mathrm{blocks}\longrightarrow\mathrm{threads}','Modelo lógico: los bloques se asignan a SM disponibles; no equivale a núcleos físicos.','grid','CUDA organiza el trabajo en una grilla, compuesta por bloques de hilos. Un kernel es la función que cada hilo ejecuta. Los bloques se asignan a multiprocesadores de flujo, llamados SM.'),
('Hilos, índices y warps','El índice global permite que cada hilo procese datos diferentes.',r'i=b_x B_x+t_x','En NVIDIA, un warp agrupa 32 hilos. La divergencia de ramas puede reducir rendimiento.','index','El índice de un hilo se calcula multiplicando el índice de bloque por su tamaño y sumando su índice local. Los hilos de un bloque se agrupan en warps de treinta y dos. Las ramas divergentes pueden disminuir el aprovechamiento.'),
('Host y dispositivo','En una GPU discreta, la CPU coordina y la GPU ejecuta los kernels.',r'\mathrm{RAM}\ \rightleftarrows\ \mathrm{VRAM}','Transferir tiene costo. Conviene reutilizar los datos que ya están en la GPU.','host','El host, la CPU, prepara los datos y solicita trabajo al dispositivo. Copia los datos a memoria de GPU y lanza el kernel. Recupera el resultado cuando hace falta. El costo de transferencia puede superar la ventaja de una operación pequeña.'),
('¿Cuándo conviene cada uno?','Elegir depende del tamaño, paralelismo, memoria y transferencias.',None,'Usá mediciones reales. Una GPU no acelera automáticamente todo código.','choice','La CPU puede convenir para tareas pequeñas, secuenciales o con pocas operaciones. La GPU brilla en matrices grandes, simulaciones paralelizables y procesamiento masivo de datos. La elección debe medirse en cada caso.')
]),
'EP068':('PROGRAMÁ EN GPU CON PYTHON',[
('CUDA desde Python','CuPy usa una API semejante a NumPy; Numba-CUDA permite definir kernels propios.',None,'Requiere una GPU NVIDIA compatible, driver y paquetes para el entorno.','stack','Para correr código en una GPU NVIDIA desde Python podemos usar CuPy, una biblioteca de arrays acelerados, o definir kernels con Numba-CUDA. Ambos requieren una GPU y un entorno CUDA compatible.'),
('Prepará el entorno CUDA','Primero verificá la GPU y el driver. Después instalá paquetes compatibles.',None,'Ejemplo para CUDA 12 y driver compatible. Elegí CUDA 12/13 según tu entorno.','setup','Con nvidia-smi verificamos si existe una GPU NVIDIA y el estado de su driver. En un entorno virtual compatible con CUDA doce podemos instalar CuPy y Numba-CUDA desde PyPI. Si el entorno usa otra versión, consultamos las instrucciones oficiales.'),
('El mismo cálculo en CPU y GPU','CuPy mueve arrays al dispositivo y ejecuta operaciones sobre ellos.',r'c_i=a_i+b_i','Para este ejemplo, el resultado esperado es [11, 22, 33, 44].','cupy','Creamos dos vectores en NumPy, residentes en RAM. Con CuPy copiamos los mismos vectores a la GPU, sumamos y recuperamos el resultado. En CPU y GPU, la expresión de suma tiene la misma forma.'),
('De RAM a VRAM y de regreso','Una transferencia explícita permite controlar dónde viven los datos.',r'\mathrm{cp.asarray}\qquad\mathrm{cp.asnumpy}','No copies cada dato innecesariamente. Conservá resultados intermedios en GPU.','trans','CuPy asarray copia un array NumPy a memoria de dispositivo. Asnumpy recupera el resultado en RAM. Si hay varias operaciones encadenadas, suele convenir mantener los arrays en la GPU.'),
('Creá tu propio kernel','Cada hilo calcula su índice global y una posición del vector.',r'c_i=a_i+b_i\quad\mathrm{si}\ i<N','El control de límite evita accesos fuera del vector.','kernel','Con Numba-CUDA usamos el decorador cuda jit para declarar un kernel que se ejecuta en la GPU y se lanza desde el host. Cada hilo obtiene su índice mediante cuda grid uno. Si el índice es válido, calcula una entrada del resultado.'),
('Lanzá el kernel desde el host','Elegimos el número de hilos por bloque y calculamos la cantidad de bloques.',r'G=\left\lceil\frac{N}{B}\right\rceil','Con N=1000 y B=256: G=4, 1024 hilos lógicos, 24 sin trabajo útil.','launch','Para mil elementos elegimos doscientos cincuenta y seis hilos por bloque. Cuatro bloques cubren los mil elementos. Los veinticuatro índices sobrantes no acceden al array gracias al control de límite.'),
('Comprobá el resultado','Copiamos el resultado a RAM y lo contrastamos con NumPy.',r'|c_i^{GPU}-c_i^{CPU}|\leq\mathrm{atol}+\mathrm{rtol}|c_i^{CPU}|','Criterio de NumPy por elemento, para valores finitos. CPU es la referencia.','verify','Tras lanzar el kernel, copiamos el array de salida a RAM; esta copia espera el trabajo correspondiente. Comprobamos la salida frente a NumPy. Para cada valor finito, el error absoluto debe ser menor o igual a la tolerancia absoluta más la tolerancia relativa por el módulo de la referencia CPU.')
]),
'EP069':('BENCHMARK CPU VS GPU',[
('Multiplicación de matrices','Cada entrada de la matriz resultado se obtiene con un producto interno.',r'C_{ij}=\sum_{k=0}^{n-1}A_{ik}B_{kj}','Para matrices densas cuadradas, el algoritmo clásico realiza O(n³) operaciones.','matmul','Comparemos una operación real: multiplicación de matrices. Cada entrada de la matriz resultado se calcula mediante productos y sumas. Para matrices cuadradas grandes, hay mucho trabajo que se puede distribuir.'),
('Mismo cálculo; dos bibliotecas','NumPy usa bibliotecas CPU optimizadas; CuPy usa bibliotecas GPU.',r'\mathbf{C}=\mathbf{A}\mathbf{B}','Compará misma forma, datos y tipo numérico; no uses bucles Python como base artificial.','benchcode','Generamos las matrices una sola vez, con los mismos datos y el mismo tipo. NumPy realiza el producto en CPU y CuPy el producto en GPU. Las bibliotecas optimizadas hacen la comparación más útil que un bucle Python ingenuo.'),
('Medí el tiempo correctamente','Las operaciones GPU pueden ser asíncronas respecto a la CPU.',r't= t_{\mathrm{fin}}-t_{\mathrm{inicio}}','Mediana de 7 repeticiones con datos residentes. Medí también el flujo completo.','timing','El reloj de CPU no sabe cuándo termina una operación asíncrona de GPU. Sincronizamos antes y después de la medición, descartamos el calentamiento y repetimos siete veces. El reloj mide tiempo de pared con datos residentes, no solo tiempo interno del kernel. Medimos además el flujo completo.'),
('Mediciones publicadas: 465 × 465','Lykov et al. (2021), producto de matrices complex128 en NVIDIA DGX-2 / V100.',r'S=\frac{16}{0.3}\approx 53.3','16 ms NumPy CPU / 0,3 ms CuPy GPU (redondeados): el estudio reporta ≈50×.','barbig','Un estudio de Lykov y colaboradores reportó dieciséis milisegundos con NumPy en CPU y cero coma tres milisegundos con CuPy en una V100 para matrices complejas de cuatrocientos sesenta y cinco por cuatrocientos sesenta y cinco. Con esos tiempos redondeados, la división da cincuenta y tres coma tres; los autores informan una aceleración cercana a cincuenta veces. Son mediciones publicadas, no nuestras.'),
('Una matriz pequeña puede perder','En el mismo estudio, para matrices 10 × 10: CPU NumPy y GPU PyTorch.',r'S=5.8/27\approx 0.21','5,8 µs CPU; 27 µs mejor GPU (PyTorch). No es el mismo backend GPU del caso anterior.','barsmall','En ese mismo estudio, cuando la matriz es de diez por diez, NumPy tarda cinco coma ocho microsegundos y el mejor backend GPU, PyTorch, veintisiete. No es CuPy en esa segunda medición. El caso ilustra el costo fijo de usar una GPU en problemas pequeños.'),
('Cómputo frente a tiempo total','En un flujo secuencial, sin solapamiento, sumamos sus tiempos parciales.',r't_{total}=t_{H\to D}+t_{calculo}+t_{D\to H}+t_{otros}','Medí el tiempo total de pared. Con solapamiento no se suman directamente las etapas.','total','Distinguimos el cálculo con arrays residentes del flujo completo. Si las etapas no se solapan, sus duraciones se suman; en presencia de solapamiento medimos directamente el tiempo total de pared. Si necesitamos copiar de ida y vuelta cada vez, podemos perder toda la aceleración.'),
('Repetí el benchmark vos mismo','Con el script podés medir tamaños, error numérico y aceleración en tu GPU.',r'S=\frac{\operatorname{mediana}(t_{CPU})}{\operatorname{mediana}(t_{GPU})}','El resultado depende del hardware, biblioteca, precisión, tamaño y carga.','repro','El benchmark reproducible compara distintos tamaños, usa los mismos datos, verifica el error y reporta ambos tiempos de GPU. No hay un factor de aceleración universal. Elegí el computador que minimiza el tiempo real para tu problema.')
])}
def txt(d,xy,s,n=33,c=WHITE,b=False,a=None):
    assert font(n,b).getlength(s) < 920, s
    d.text(xy,s,font=font(n,b),fill=c,anchor=a)
def mid(d,y,s,n=33,c=WHITE,b=False):txt(d,(510,y),s,n,c,b,'mt')
def box(d,b,c=GRID):d.rounded_rectangle(b,20,fill=PANEL,outline=c,width=4)
def arr(d,a,b,c=CYAN):
    d.line((a,b),fill=c,width=6);t=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon([b,(b[0]-19*math.cos(t-.5),b[1]-19*math.sin(t-.5)),(b[0]-19*math.cos(t+.5),b[1]-19*math.sin(t+.5))],fill=c)
def labelbox(d,b,title,sub='',col=CYAN):
    box(d,b,col);x=(b[0]+b[2])//2
    txt(d,(x,b[1]+20),title,34,CYAN if col==GRID else col,True,'mt')
    if sub:txt(d,(x,b[1]+78),sub,27,WHITE,False,'mt')
def code(d,ls,title,y=555,sz=35,active=1,w=820):
    b=(100,y,100+w,y+95+len(ls)*int(sz*1.5));box(d,b)
    txt(d,(125,y+20),title,32,CYAN,True)
    ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',sz)
    step=int(sz*1.5)
    for i,l in enumerate(ls):
        assert ff.getlength(l)<w-55,(l,ff.getlength(l),w,sz)
        if i==min(len(ls)-1,int(active*len(ls))):d.rounded_rectangle((115,y+75+i*step,100+w-15,y+75+(i+1)*step),10,fill='#173f4a')
        d.text((125,y+75+i*step),l,font=ff,fill=WHITE if not l.startswith('#') else MUTED)
def flow(d,rows,u):
    n=len(rows);h=155 if n==4 else 205;step=205 if n==4 else 255
    for i,(a,b) in enumerate(rows):
        y=540+i*step;labelbox(d,(120,y,900,y+h),a,b,AMBER if i==min(n-1,int(u*n)) else GRID)
        if i<n-1:arr(d,(510,y+h),(510,y+step-8))
def vector(d,v,y,col):
    for i,val in enumerate(v):
        x=180+i*165;box(d,(x,y,x+135,y+90),col);txt(d,(x+67,y+45),str(val),37,WHITE,True,'mm')
def art(k,u=1):
    im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
    if k=='arch':
        for x,title,rows,cols,size,col in [(95,'CPU',2,2,115,AMBER),(530,'GPU',6,6,45,CYAN)]:
            box(d,(x,555,x+405,1065),col);txt(d,(x+202,585),title,44,col,True,'mt')
            gap=12 if rows==2 else 8;ww=cols*(size+gap)-gap;xx=x+(405-ww)//2
            for j in range(rows):
                for i in range(cols):
                    idx=j*cols+i;fill=col if idx<int(rows*cols*u) else GRID
                    d.rounded_rectangle((xx+i*(size+gap),675+j*(size+gap),xx+i*(size+gap)+size,675+j*(size+gap)+size),9,fill=fill)
        mid(d,1120,'Pocos núcleos complejos   |   Muchos recursos SIMT',28,MUTED,True)
        mid(d,1225,'Esquema conceptual, no conteo real',31,WHITE)
        mid(d,1290,'Ambos admiten paralelismo',32,CYAN,True)
    elif k=='add':
        mid(d,535,'Vector A',36,CYAN,True);vector(d,[1,2,3,4],590,GRID)
        mid(d,720,'Vector B',36,CYAN,True);vector(d,[10,20,30,40],775,GRID)
        for i in range(4):
            x=247+i*165;arr(d,(x,870),(x,1010),AMBER if i==min(3,int(u*4)) else CYAN)
        mid(d,1020,'A + B',35,CYAN,True);vector(d,[11,22,33,44],1080,CYAN)
        mid(d,1240,'Cada posición se calcula independientemente',31,MUTED)
    elif k=='grid':
        box(d,(95,535,925,1190));mid(d,560,'GRILLA',39,CYAN,True)
        for j in range(2):
            for i in range(2):
                x=140+i*390;y=650+j*250;idx=j*2+i
                box(d,(x,y,x+350,y+210),AMBER if idx==min(3,int(u*4)) else GRID)
                txt(d,(x+175,y+18),f'Bloque {idx}',30,WHITE,True,'mt')
                for q in range(2):
                    for p in range(4):
                        d.rounded_rectangle((x+37+p*70,y+75+q*64,x+90+p*70,y+126+q*64),7,fill=CYAN if idx==min(3,int(u*4)) else GRID)
        mid(d,1240,'Cada celda representa un hilo lógico',30,MUTED)
        mid(d,1300,'Ejemplo: 4 bloques × 8 hilos',31,WHITE,True)
    elif k=='index':
        for j in range(2):
            y=575+j*195;labelbox(d,(120,y,900,y+160),f'Bloque {j}',f'Índices globales: {j*4}, {j*4+1}, {j*4+2}, {j*4+3}',AMBER if j==min(1,int(u*2)) else GRID)
        mid(d,1005,'Ejemplo: B = 4; bloque 1, hilo 2',35,CYAN,True)
        place_formula(im,r'i=1\times4+2=6',(110,1080,910,1180));mid(d,1280,'Warp NVIDIA: 32 hilos (no este ejemplo de 4)',28,MUTED)
    elif k in ('host','trans'):
        flow(d,[('CPU / RAM','Arrays NumPy'),('TRANSFERENCIA H → D','cp.asarray(x)' if k=='trans' else 'Copiar datos al dispositivo'),('GPU / VRAM','Kernel CUDA u operación CuPy'),('TRANSFERENCIA D → H','cp.asnumpy(y)' if k=='trans' else 'Recuperar el resultado')],u)
    elif k=='choice':
        labelbox(d,(115,545,915,790),'CPU','Control, tareas pequeñas y ramas',AMBER if u<.5 else GRID)
        labelbox(d,(115,865,915,1110),'GPU','Matrices, simulación, datos paralelos',CYAN if u>=.5 else GRID)
        mid(d,1210,'No hay un ganador universal',36,WHITE,True)
        mid(d,1275,'Evaluá el tiempo total del problema',31,CYAN)
    elif k=='stack':
        flow(d,[('PYTHON','Programa del host'),('CuPy / Numba-CUDA','Operaciones o kernel propio'),('GPU NVIDIA','CUDA y driver compatible')],u)
    elif k=='setup':
        code(d,['nvidia-smi','','python -m venv gpu_env','source gpu_env/bin/activate','','pip install "cupy-cuda12x[ctk]"','pip install "numba-cuda[cu12]"'],'Terminal / ejemplo Linux, CUDA 12',565,34,u)
        mid(d,1115,'Requiere driver NVIDIA compatible',35,CYAN,True)
        mid(d,1195,'No instales dos variantes de CuPy',31,AMBER)
        mid(d,1260,'Consultá compatibilidad CUDA 12 o 13',31,MUTED)
    elif k=='cupy':
        code(d,['import numpy as np','import cupy as cp','a = np.array([1,2,3,4])','b = np.array([10,20,30,40])','c_cpu = a + b','ag = cp.asarray(a)','bg = cp.asarray(b)','c_gpu = ag + bg','print(cp.asnumpy(c_gpu))'],'Python / ejemplo completo',540,35,u)
        mid(d,1200,'Salida esperada',34,CYAN,True);vector(d,[11,22,33,44],1260,CYAN)
    elif k=='kernel':
        code(d,['from numba import cuda','','@cuda.jit','def sumar(a,b,c):','    i = cuda.grid(1)','    if i < a.size:','        c[i] = a[i] + b[i]'],'Kernel CUDA en Python',565,35,u);mid(d,1090,'Cada hilo escribe una posición distinta',32,CYAN,True)
        mid(d,1160,'i ≥ N: no lee ni escribe el vector',31,AMBER)
    elif k=='launch':
        code(d,['import numpy as np','a = np.arange(1000,','              dtype=np.float32)','b = a.copy()','ag = cuda.to_device(a)','bg = cuda.to_device(b)','cg = cuda.device_array_like(ag)','B = 256','G = (a.size + B - 1) // B','sumar[G, B](ag, bg, cg)'],'Host / continuación',535,34,u)
        mid(d,1170,'4 bloques · 256 hilos = 1024',36,CYAN,True)
        for i in range(4):
            x=120+i*198;box(d,(x,1235,x+174,1310),AMBER if i==min(3,int(u*4)) else GRID);txt(d,(x+87,1272),str(i),32,WHITE,True,'mm')
        mid(d,1350,'24 índices sobrantes protegidos',30,MUTED)
    elif k=='verify':
        code(d,['resultado = cg.copy_to_host()','esperado = a + b','','np.testing.assert_allclose(','    resultado, esperado,','    rtol=1e-5, atol=1e-6,','    equal_nan=False)','print(resultado[:4])'],'Host / validar',565,34,u)
        mid(d,1120,'Salida esperada: [0. 2. 4. 6.]',34,CYAN,True);mid(d,1210,'Comparar con una referencia CPU',33,WHITE)
    elif k=='matmul':
        mid(d,550,'A × B = C',44,CYAN,True)
        for x,title,nums,col in [(120,'A',[[1,2],[3,4]],AMBER),(420,'B',[[5,6],[7,8]],CYAN),(715,'C',[[19,22],[43,50]],GRID)]:
            txt(d,(x+95,650),title,40,CYAN,True,'mt')
            for j,row in enumerate(nums):
                for i,v in enumerate(row):
                    xx=x+i*98;yy=720+j*98
                    box(d,(xx,yy,xx+91,yy+91),CYAN if title=='C' and i+j<=int(u*2) else col)
                    txt(d,(xx+45,yy+45),str(v),37,WHITE,True,'mm')
        mid(d,1010,'C₀₀ = 1×5 + 2×7 = 19',41,WHITE,True)
        mid(d,1140,'Cada elemento: suma de productos',32,CYAN)
        mid(d,1230,'Más trabajo paralelo para n grande',31,MUTED)
    elif k=='benchcode':
        code(d,['import os, numpy as np','os.environ["CUPY_TF32"]="0"','import cupy as cp','rng = np.random.default_rng(7)','n = 2048','A = rng.random((n,n),dtype=np.float32)','B = rng.random((n,n),dtype=np.float32)','C_cpu = A @ B','Ag = cp.asarray(A)','Bg = cp.asarray(B)','C_gpu = Ag @ Bg'],'Mismo problema / CPU y GPU',530,33,u)
        mid(d,1270,'FP32 en ambas; TF32 desactivado',33,CYAN,True)
        mid(d,1330,'Iguales entradas: A y B',31,MUTED)
    elif k=='timing':
        code(d,['from time import perf_counter','from statistics import median','s = cp.cuda.get_current_stream()','sync = s.synchronize','Ag @ Bg             # warm-up','sync()','tiempos = []','for _ in range(7):','    sync()','    t0 = perf_counter()','    Cg = Ag @ Bg','    sync()','    tiempos.append(perf_counter()-t0)','t_gpu = median(tiempos)'],'Cronometrar GPU / cálculo',525,32,u)
        mid(d,1325,'Tiempo de pared con datos residentes',30,CYAN,True)
        mid(d,1380,'No incluye la copia inicial/final',31,MUTED)
    elif k in ('barbig','barsmall'):
        big=k=='barbig';a,b=(16,.3) if big else (5.8,27);unit='ms' if big else 'µs';mx=max(a,b)
        mid(d,535,'MEDICIONES DEL ESTUDIO (2021)',35,CYAN,True)
        for j,(val,name,col) in enumerate([(a,'NumPy / CPU',AMBER),(b,'CuPy / GPU' if big else 'PyTorch / GPU',CYAN)]):
            y=680+j*285;txt(d,(125,y),name,38,col,True);box(d,(125,y+65,895,y+150),GRID)
            xx=125+max(2,int(770*val/mx*max(.05,u)));d.rounded_rectangle((125,y+65,xx,y+150),15,fill=col)
            txt(d,(125,y+167),f'{val:g} {unit}',40,WHITE,True)
        mid(d,1250,'≈50× según los autores' if big else 'GPU más lenta en este caso',40,CYAN if big else AMBER,True)
        mid(d,1320,'Lykov et al., §III-E.1, DGX-2 / V100',27,MUTED)
    elif k=='total':
        flow(d,[('H → D','Transferencia inicial'),('CÁLCULO','Datos en GPU'),('D → H','Obtener la salida'),('RESULTADO','Tiempo total medido')],u)
    elif k=='repro':
        code(d,['_ = A @ B    # warm-up CPU','tiempos = []','for _ in range(7):','    t0 = perf_counter()','    C_cpu = A @ B','    tiempos.append(perf_counter()-t0)','t_cpu = median(tiempos)','np.testing.assert_allclose(','    cp.asnumpy(Cg), C_cpu,','    rtol=2e-4, atol=1e-3,','    equal_nan=False)','print(t_cpu / t_gpu)'],'CPU / verificación y aceleración',535,32,u)
        mid(d,1225,'Repetí con n = 128, 512, 1024, 2048',31,CYAN,True)
        mid(d,1300,'Script: GPU cálculo y tiempo total',31,MUTED)
    else:raise ValueError(k)
    return im
def frame(ep,i,u=1):
    topic,rows=D[ep];a,b,c,e,k,_=rows[i-1]
    return compose(art(k,u),topic,dict(title=a,definition=b,formula=c or '',application=e),i,len(rows),ep,u)
CS=[
('CPU, GPU y modelo CUDA','01 / Elegir el procesador',[('CPU',r'\mathrm{CPU}:\ \mathrm{latencia}','Núcleos generalistas; control, tareas pequeñas y dependencia secuencial.'),('GPU',r'\mathrm{GPU}:\ \mathrm{rendimiento}','Procesamiento masivo de datos paralelos; no todos los programas aceleran.'),('CUDA',r'\mathrm{grid}\longrightarrow\mathrm{blocks}\longrightarrow\mathrm{threads}','Kernel: función ejecutada por hilos. Bloques asignados a SM; warp NVIDIA: 32 hilos.')],'Los hilos lógicos no son núcleos físicos.'),
('Python con CUDA','02 / NumPy y CuPy',[('COPIAR A VRAM',r'\mathrm{cp.asarray}(a)','Convierte array NumPy en array CuPy residente en dispositivo.'),('CALCULAR',r'C=A\,B\quad\mathrm{o}\quad c_i=a_i+b_i','Usar CuPy para operaciones de arrays; sintaxis similar a NumPy.'),('DEVOLVER A RAM',r'\mathrm{cp.asnumpy}(c)','Recuperar el resultado; mantener intermedios en GPU evita transferencias.')],'GPU NVIDIA compatible + driver + paquetes del entorno.'),
('Kernel propio con Numba-CUDA','03 / Índices y lanzamiento',[('DECLARACIÓN',r'\mathrm{cuda.jit}','Decorador @cuda.jit. Dentro: i = cuda.grid(1).'),('DIMENSIONAMIENTO',r'G=\left\lceil N/B\right\rceil','Python: G = (N+B-1)//B. Lanzar kernel[G,B](...).'),('CONTROL DE LÍMITE',r'i<N\quad\Rightarrow\quad c_i=a_i+b_i','N=1000, B=256 → G=4; 24 hilos sin trabajo útil.')],'Validar salida con NumPy y tolerancias numéricas.'),
('Medición de rendimiento','04 / Comparar sin sesgos',[('CÁLCULO CPU Y GPU',r'S=\frac{t_{CPU}}{t_{GPU}}','Mismo problema, datos, precisión y bibliotecas optimizadas.'),('CRONÓMETRO',r't=\operatorname{mediana}(t_1,\ldots,t_7)','Calentamiento; sincronizar GPU antes y después; repetir varios ensayos.'),('FLUJO COMPLETO',r't_{total}=t_{H\to D}+t_{calculo}+t_{D\to H}+t_{otros}','Suma solo sin solapamiento; medir tiempo total y declarar hardware y condiciones.')],'Si S > 1, la GPU es más rápida para la medición definida.')]
CS.append(('Preparar el entorno CUDA','05 / Ejemplo Linux con CUDA 12',[],'Elegir los paquetes según driver, GPU, versión de CUDA y documentación oficial.'))
def card(i):
    title,sub,rows,end=CS[i-1];im,d=cs.page('CS026',title,sub,i,len(CS),'PROGRAMACIÓN GPU')
    if i==5:
        cs.box(d,(60,260,1020,780),'TERMINAL / entorno virtual')
        ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',31)
        ls=['nvidia-smi','python -m venv gpu_env','source gpu_env/bin/activate','pip install "cupy-cuda12x[ctk]"','pip install "numba-cuda[cu12]"']
        for j,l in enumerate(ls):
            assert ff.getlength(l)<900
            d.text((90,350+j*75),l,font=ff,fill=cs.FG)
        cs.box(d,(60,830,1020,1055),'CONDICIONES')
        assert cs.wrapped(d,(90,905),'Driver NVIDIA compatible. No mezclar instalaciones de CuPy para distintas versiones CUDA.',900,30,cs.MUTED)<1045
        assert cs.wrapped(d,(77,1110),end,935,32,cs.TEAL,True)<1260
        return im
    for j,(a,b,c) in enumerate(rows):
        y=260+j*260;cs.box(d,(60,y,1020,y+235),a);place_formula(im,b,(90,y+67,990,y+139));assert cs.wrapped(d,(90,y+157),c,900,26,cs.MUTED)<y+238
    assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
    return im
def main(out):
    out.mkdir(parents=True,exist_ok=True);records=[]
    assert np.array_equal(np.array([1,2,3,4])+np.array([10,20,30,40]),[11,22,33,44])
    z=np.arange(1000,dtype=np.float32);assert np.array_equal((z+z)[:4],[0,2,4,6])
    assert (1000+255)//256==4 and 4*256-1000==24
    assert np.array_equal(np.array([[1,2],[3,4]])@np.array([[5,6],[7,8]]),[[19,22],[43,50]])
    assert abs(5.8/27-.21)<.01 and abs(16/.3-53.33333)<1e-4
    for ep,(topic,rows) in D.items():
        story=[]
        for i,row in enumerate(rows,1):
            version='v1.0' if ep=='EP067' else 'v1.1';p=out/f'{ep}_{version}_{i:02}.png';frame(ep,i).save(p,optimize=True)
            assert content_pixel_change(art(row[4],.4),art(row[4],1),ep), (ep,i)
            records.append(dict(id=ep,scene=i,title=row[0],file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
            story.append(dict(scene=i,title=row[0],definition=row[1],formula=row[2] or '',application=row[3],voiceover=row[-1]))
        (out/f'{ep}_storyboard.json').write_text(json.dumps(dict(episode=ep,version=version,status='PENDING_APPROVAL',target_seconds=85 if ep!='EP069' else 100,scenes=story),ensure_ascii=False,indent=2)+'\n')
        (out/f'{ep}_guion.md').write_text('# '+topic+'\n\n'+'\n\n'.join(f'## Escena {i}: {r[0]}\n\n{r[-1]}' for i,r in enumerate(rows,1))+'\n')
    for i,s in enumerate(CS,1):
        p=cs.export(card(i),'CS026',i,out);records.append(dict(id='CS026',scene=i,title=s[0],file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
    (out/'manifest.json').write_text(json.dumps(dict(version='v1.1',state='PENDING_APPROVAL',frames=records,benchmark='Datos publicados Lykov et al. (2021), no medición propia; CPU/GPU propios pendientes de acceso a GPU',pre_qa='CPU math examples PASS; GPU execution not performed'),ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main(Path(sys.argv[1]))
