import numpy as np
from scipy import signal
C='#0ed6c2';A='#ffc66a';G='#85de91';P='#ff829b'
def series(label,x,y,c=C,style='line'):return(label,np.asarray(x),np.asarray(y),c,style)
def plot(s,x,y,extra='',log=False):return('plot',s,x,y,extra,log)
def diagram(boxes,extra=''):return('diagram',boxes,extra)

TITLE='EP005 Muestreo y aliasing'
SCENES=[('01 / SEÑALES', 'La realidad no siempre es digital', ['Una señal continua se convierte', 'en una secuencia de muestras.'], 'Un microcontrolador recibe señales físicas en instantes discretos. Si medís demasiado lentamente, una frecuencia alta puede parecer otra frecuencia distinta. Veámoslo.'), ('02 / MUESTREO', 'Tomar muestras periódicas', ['f = 3 Hz · fs = 12 Hz', 'Tₛ = 1/fs'], 'Tomamos doce muestras por segundo de una señal senoidal de tres hertz. La secuencia conserva información suficiente para reconstruirla bajo las condiciones ideales del teorema de muestreo.'), ('03 / ALIAS', 'Dos señales, mismas muestras', ['f = 15 Hz y f = 3 Hz', 'fs = 12 Hz'], 'Pero si la frecuencia sube a quince hertz, obtenemos exactamente las mismas muestras. La razón es que quince menos doce es tres.'), ('04 / NYQUIST', 'La frecuencia aparente', ['fₐ = |f − m·fs|', 'm elige el alias en [0, fs/2].'], 'La frecuencia observable se pliega al intervalo entre cero y la mitad de la frecuencia de muestreo. Aumentar la frecuencia física no garantiza que la secuencia cambie.'), ('05 / PROTECCIÓN', 'Filtrar antes de digitalizar', ['Limitar ancho de banda analógico.', 'Elegir margen de muestreo.'], 'Para reconstrucción ideal de una señal limitada en banda, el muestreo debe superar el doble de su máxima frecuencia. Un filtro antialias analógico atenúa componentes fuera de banda.'), ('06 / CONTROL', 'El filtro tiene un costo', ['Atenuación, fase y retardo.', 'Diseñar conjuntamente con el controlador.'], 'En control, el filtro puede introducir desfase y alterar la estabilidad. Hay que comprobar el lazo completo. Muestreo y filtrado no se eligen de manera aislada.')]
t=np.linspace(0,1,1001);k=np.arange(13)/12;f=np.linspace(0,36,401)
def wave(t,h):return np.sin(2*np.pi*h*t)
def scene_data(i):
 if i==1:return diagram([('Señal física','x(t)'),('ADC','Una muestra cada Tₛ'),('Secuencia','x[k] = x(kTₛ)')],'Modelo ideal, sin cuantización')
 if i==2:return plot([series('Seno 3 Hz',t,wave(t,3)),series('12 muestras/s',k,wave(k,3),A,'dots')],'Tiempo (s)','Amplitud','Cuatro muestras por período')
 if i==3:return plot([series('15 Hz',t,wave(t,15),P),series('3 Hz',t,wave(t,3)),series('Muestras',k,wave(k,15),A,'dots')],'Tiempo (s)','Amplitud','Muestras idénticas: alias de 3 Hz')
 if i==4:return plot([series('Frecuencia aparente',f,np.abs((f+6)%12-6))],'Frecuencia real (Hz)','Alias (Hz)','fs = 12 Hz · Nyquist = 6 Hz')
 if i==5:return diagram([('Señal física','Componentes útiles y no útiles'),('Filtro analógico','Atenúa antes de muestrear'),('ADC','fs > 2fmax en caso ideal')],'El filtro real tiene transición')
 return plot([series('|H| · filtro RC',f,1/np.sqrt(1+(f/4)**2))],'Frecuencia (Hz)','Ganancia','Atenuar componentes altas también altera fase')
if __name__=='__main__':
 assert np.max(abs(wave(k,15)-wave(k,3)))<1e-13
 assert abs(abs((15+6)%12-6)-3)<1e-12
 print('Aliasing 13 muestras exactas a tolerancia 1e-13; plegado PASS')
