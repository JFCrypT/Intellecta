import numpy as np
from scipy import signal
C='#0ed6c2';A='#ffc66a';G='#85de91';P='#ff829b'
def series(label,x,y,c=C,style='line'):return(label,np.asarray(x),np.asarray(y),c,style)
def plot(s,x,y,extra='',log=False):return('plot',s,x,y,extra,log)
def diagram(boxes,extra=''):return('diagram',boxes,extra)

TITLE='EP031 Filtros activos'
SCENES=[('01 / FILTRADO', 'Una señal con tres componentes', ['20, 100 y 500 Hz.', 'Las tres frecuencias llegan juntas.'], 'Una señal eléctrica puede contener frecuencias mezcladas. ¿Cómo seleccionamos unas sin eliminar las otras? Vamos a observar cuatro filtros, tanto en el tiempo como en frecuencia.'), ('02 / FRECUENCIA', 'Separar virtualmente la señal', ['Cada seno tiene una frecuencia', 'y una amplitud propia.'], 'Representamos la entrada como la suma de tres senoidales de igual amplitud. El espectro muestra tres componentes. Cada filtro modifica sus amplitudes y fases.'), ('03 / PASA BAJOS', 'Conservar la componente lenta', ['Corte nominal de 50 Hz.', 'Modelo Butterworth de segundo orden.'], 'El pasa bajos atenúa frecuencias altas. Con este corte, la componente de veinte hertz domina la salida. Las otras no desaparecen completamente porque el filtro es realista, no ideal.'), ('04 / PASA ALTOS', 'Conservar la componente rápida', ['Corte nominal de 200 Hz.', 'Modelo Butterworth de segundo orden.'], 'El pasa altos hace lo contrario: atenúa las frecuencias bajas. La señal de quinientos hertz domina ahora la respuesta.'), ('05 / PASA BANDA', 'Elegir la región central', ['PA 50 Hz y PB 200 Hz', 'en cascada.'], 'Si conectamos un pasa altos y un pasa bajos en cascada, sus transferencias se multiplican. Con los cortes elegidos, la componente de cien hertz pasa preferentemente.'), ('06 / RECHAZA BANDA', 'Atenuar la región central', ['PB 50 Hz y PA 200 Hz', 'en paralelo con sumador.'], 'En cambio, para rechazar una banda, combinamos ramas en paralelo mediante un sumador. Se atenúa la región central. No se suman los módulos: cada rama tiene una fase.'), ('07 / APLICACIÓN', 'Elegir el filtro por su efecto', ['Simulación ideal en régimen permanente.', 'La transición depende del orden.'], 'El filtrado cambia forma de onda y espectro. Aumentar el orden puede mejorar la selectividad, con mayor complejidad y desfase. El diseño exige medir o calcular ambos efectos.')]
f0=np.array([20,100,500]);t=np.linspace(0,.1,1001);w=2*np.pi*f0
def H(wc,high=False):
 s=1j*w;v=2*np.pi*wc
 return (s*s if high else v*v)/(s*s+np.sqrt(2)*v*s+v*v)
pb=H(50);pa=H(200,True);bp=H(50,True)*H(200);br=H(50)+H(200,True)
def out(h):return np.imag(np.exp(1j*np.outer(t,w))@h)
def scene_data(i):
 if i==1:return plot([series('Entrada',t,out(np.ones(3)))],'Tiempo (s)','Señal (V)','Suma de tres senoidales')
 if i==2:return plot([series('Amplitudes de entrada',f0,[1,1,1],C,'dots')],'Frecuencia (Hz)','Amplitud (V)','20 · 100 · 500 Hz')
 if i in (3,4,5,6):
  h=[pb,pa,bp,br][i-3];return plot([series('Entrada',t,out(np.ones(3)),P),series('Salida',t,out(h))],'Tiempo (s)','Señal (V)','Módulos: '+ ' · '.join(f'{abs(x):.2f}' for x in h))
 return plot([series('PB',f0,abs(pb),C,'dots'),series('PA',f0,abs(pa),A,'dots'),series('Pasa banda',f0,abs(bp),G,'dots'),series('Rechaza banda',f0,abs(br),P,'dots')],'Frecuencia (Hz)','Ganancia','Ganancias en 20, 100 y 500 Hz')
if __name__=='__main__':
 assert np.argmax(abs(pb))==0 and np.argmax(abs(pa))==2 and np.argmax(abs(bp))==1
 assert abs(br[1])<min(abs(br[0]),abs(br[2]))
 b,a=signal.butter(2,2*np.pi*50,analog=True);assert np.max(abs(signal.freqs(b,a,w)[1]-pb))<1e-12
 print('Butterworth SciPy y composición compleja de ramas PASS')
