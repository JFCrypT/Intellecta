import numpy as np
from scipy import signal
C='#0ed6c2';A='#ffc66a';G='#85de91';P='#ff829b'
def series(label,x,y,c=C,style='line'):return(label,np.asarray(x),np.asarray(y),c,style)
def plot(s,x,y,extra='',log=False):return('plot',s,x,y,extra,log)
def diagram(boxes,extra=''):return('diagram',boxes,extra)

TITLE='EP033 Modelos de primer y segundo orden'
SCENES=[('01 / MODELOS', 'Dos sistemas, el mismo escalón', ['¿Por qué uno sube lentamente', 'y el otro se pasa de la referencia?'], 'Los modelos de primer y segundo orden permiten anticipar cómo responde un sistema dinámico. Comparemos dos modelos estándar de ganancia unitaria ante el mismo escalón.'), ('02 / PRIMER ORDEN', 'Una constante de tiempo', ['M(s) = K/(Ts+1)', 'Aquí K=1 y T=0,5 s.'], 'El primer orden tiene un polo real en menos uno sobre T. La respuesta alcanza aproximadamente el sesenta y tres por ciento luego de una constante de tiempo.'), ('03 / SEGUNDO ORDEN', 'Dos parámetros dinámicos', ['M(s) = ωn²/(s²+2ξωn·s+ωn²)', 'ωn = 4 rad/s · ξ = 0,5'], 'En segundo orden aparece una ecuación característica cuadrática. La frecuencia natural define una escala temporal y el coeficiente de amortiguamiento determina el carácter de los polos.'), ('04 / AMORTIGUAMIENTO', 'Cambiar ξ cambia la curva', ['0 < ξ < 1: oscilación amortiguada.', 'ξ ≥ 1: sin oscilación.'], 'Manteniendo fija la frecuencia natural, cambiamos solo el amortiguamiento. Un sistema subamortiguado presenta sobreimpulso. En el modelo crítico se separan las respuestas oscilatorias y no oscilatorias.'), ('05 / MEDIR', 'Sobreimpulso y tiempo de pico', ['ωd = ωn√(1−ξ²)', 'tp = π/ωd'], 'En este caso, el pico aparece cerca de cero coma nueve segundos y supera dieciséis por ciento el valor final. Un diseño puede buscar reducir este sobreimpulso.'), ('06 / DISEÑO', 'No confundir velocidad y estabilidad', ['Elegir T, ξ y ωn según requisitos.', 'Verificar banda de establecimiento.'], 'Una respuesta rápida puede tener demasiado sobreimpulso. Las especificaciones deben analizar en conjunto rapidez, amortiguamiento y estabilidad. El modelo se compara después con la respuesta real.')]
t=np.linspace(0,5,501);first=1-np.exp(-t/.5);w=4
def sec(z):return signal.step(signal.TransferFunction([16],[1,8*z,16]),T=t)[1]
tp=np.pi/(w*np.sqrt(.75));mo=np.exp(-np.pi*.5/np.sqrt(.75))
def scene_data(i):
 if i==1:return plot([series('Primer orden',t,first),series('Segundo orden',t,sec(.5),A)],'Tiempo (s)','Salida unitaria','Misma referencia y ganancia final')
 if i==2:return plot([series('Primer orden',t,first),series('T = 0,5 s',[.5],[1-np.exp(-1)],A,'dots')],'Tiempo (s)','Salida','Polo s = −2')
 if i==3:return diagram([('Ecuación característica','s² + 2ξωn·s + ωn² = 0'),('Frecuencia natural','ωn = 4 rad/s'),('Amortiguamiento','ξ = 0,5 · polos −2 ± j3,464')],'Modelo estándar de ganancia unitaria')
 if i==4:return plot([series('ξ = 0,25',t,sec(.25)),series('ξ = 1',t,sec(1),A),series('ξ = 2',t,sec(2),G)],'Tiempo (s)','Salida','ωn constante: 4 rad/s')
 if i==5:return plot([series('ξ = 0,5',t,sec(.5)),series('Pico',[tp],[1+mo],A,'dots')],'Tiempo (s)','Salida',f'tp ≈ {tp:.3f} s · MO ≈ {100*mo:.2f}%')
 return plot([series('ξ = 0,5',t,sec(.5)),series('+2 %',t,np.full(len(t),1.02),A),series('−2 %',t,np.full(len(t),.98),G)],'Tiempo (s)','Salida','Establecimiento: permanecer dentro de la banda')
if __name__=='__main__':
 z=.5;wd=w*np.sqrt(1-z*z);y=1-np.exp(-z*w*t)*(np.cos(wd*t)+z*w/wd*np.sin(wd*t));assert np.max(abs(y-sec(.5)))<1e-12
 assert abs(sec(.5).max()-(1+mo))<1e-4
 print('Respuesta analítica/SciPy, sobreimpulso y pico PASS')
