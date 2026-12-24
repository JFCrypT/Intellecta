import numpy as np
from scipy import signal
C='#0ed6c2';A='#ffc66a';G='#85de91';P='#ff829b'
def series(label,x,y,c=C,style='line'):return(label,np.asarray(x),np.asarray(y),c,style)
def plot(s,x,y,extra='',log=False):return('plot',s,x,y,extra,log)
def diagram(boxes,extra=''):return('diagram',boxes,extra)

TITLE='EP043 Bode y márgenes'
SCENES=[('01 / FRECUENCIA', '¿Qué pasa si la señal cambia rápido?', ['Ganancia y fase dependen', 'de la frecuencia.'], 'Un sistema lineal transforma una sinusoide en otra sinusoidal de igual frecuencia, pero distinta amplitud y fase. Bode nos permite observar esos cambios.'), ('02 / GANANCIA', 'Medir amplitud en decibeles', ['L(s) = 4/(s+1)³', 'Lazo abierto, realimentación unitaria.'], 'Tomamos este ejemplo de tres polos estables. Evaluamos la transferencia de lazo en ese igual a jota omega. El módulo se expresa en decibeles, sobre un eje logarítmico.'), ('03 / FASE', 'Medir el retraso angular', ['∠L(jω) = −3 arctan(ω)', 'Misma escala de frecuencia.'], 'El segundo gráfico registra el desfase. A frecuencias bajas se aproxima a cero grados; cada polo aporta retraso de fase al aumentar la frecuencia.'), ('04 / MARGEN DE FASE', 'Leer a 0 dB', ['ωcg: cruce de ganancia.', 'MF = 180° + ∠L(jωcg).'], 'Cuando el módulo cruza cero decibeles, miramos la fase. La diferencia respecto de menos ciento ochenta grados es el margen de fase.'), ('05 / MARGEN DE GANANCIA', 'Leer a −180°', ['ωcp: cruce de fase.', 'MG = −20 log₁₀|L(jωcp)|.'], 'En el cruce de menos ciento ochenta grados, medimos cuánto podría aumentar la ganancia antes de alcanzar cero decibeles. Aquí queda un margen positivo de aproximadamente seis decibeles.'), ('06 / COMPROBAR', 'Más ganancia no siempre mejora', ['Para K=8 aparecen polos imaginarios.', 'Para K=10 el ejemplo es inestable.'], 'En este lazo concreto, aumentando la ganancia hasta ocho alcanzamos estabilidad marginal. Con diez, la respuesta crece. Los márgenes ayudan a diseñar, pero para casos generales también verificamos la estabilidad de lazo cerrado.')]
K=4;w=np.logspace(-2,2,401);mag=lambda w:20*np.log10(4/(1+w*w)**1.5);phase=lambda w:-3*np.degrees(np.arctan(w))
wg=np.sqrt(4**(2/3)-1);wp=np.sqrt(3);mf=180+phase(wg);mg=-mag(wp)
t=np.linspace(0,12,601)
def step(k):return signal.step(signal.TransferFunction([k],[1,3,3,1+k]),T=t)[1]
def scene_data(i):
 if i==1:
  x=np.linspace(0,12,401);h=4/(1+1j)**3
  return plot([series('Entrada',x,np.sin(x)),series('Salida régimen permanente',x,np.imag(h*np.exp(1j*x)),A)],'Tiempo (s)','Amplitud','ω = 1 rad/s · ganancia y fase')
 if i==2:return plot([series('Magnitud',np.log10(w),mag(w)),series('0 dB',np.log10(w),np.zeros(len(w)),A)],'ω (rad/s, escala log)','Ganancia (dB)','L(s) = 4/(s+1)³',True)
 if i==3:return plot([series('Fase',np.log10(w),phase(w)),series('−180°',np.log10(w),np.full(len(w),-180),A)],'ω (rad/s, escala log)','Fase (°)','Tres polos → −270° asintótico',True)
 if i==4:return plot([series('Fase',np.log10(w),phase(w)),series('−180°',np.log10(w),np.full(len(w),-180),A),series('En ωcg',[np.log10(wg)],[phase(wg)],G,'dots')],'ω (rad/s, escala log)','Fase (°)',f'ωcg = {wg:.2f} rad/s · MF = {mf:.1f}°',True)
 if i==5:return plot([series('Magnitud',np.log10(w),mag(w)),series('0 dB',np.log10(w),np.zeros(len(w)),A),series('En ωcp',[np.log10(wp)],[mag(wp)],G,'dots')],'ω (rad/s, escala log)','Ganancia (dB)',f'ωcp = {wp:.2f} rad/s · MG = {mg:.2f} dB',True)
 return plot([series('K=4: estable',t,step(4)),series('K=8: marginal',t,step(8),A),series('K=10: inestable',t,step(10),P)],'Tiempo (s)','C(t)','Polos de (s+1)³ + K = 0')
if __name__=='__main__':
 assert abs(mag(wg))<1e-12 and abs(phase(wp)+180)<1e-12 and abs(mg-20*np.log10(2))<1e-12
 for k,expected in [(4,-1),(8,0),(10,1)]:
  v=max(np.real(np.roots([1,3,3,1+k])));assert (abs(v)<1e-12 if expected==0 else v*expected>0)
 print('Cruces analíticos, márgenes y polos del lazo cerrado PASS')
