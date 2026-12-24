import numpy as np
from scipy import signal
C='#0ed6c2';A='#ffc66a';G='#85de91';P='#ff829b'
def series(label,x,y,c=C,style='line'):return(label,np.asarray(x),np.asarray(y),c,style)
def plot(s,x,y,extra='',log=False):return('plot',s,x,y,extra,log)
def diagram(boxes,extra=''):return('diagram',boxes,extra)

TITLE='EP002 RC, RL y RLC'
SCENES=[('01 / TRANSITORIOS', 'La misma entrada, tres respuestas', ['Un escalón no produce siempre', 'una salida instantánea.'], 'Cuando conectás una fuente a un circuito, los elementos que almacenan energía determinan cómo evoluciona la tensión o la corriente. Comparemos tres circuitos serie ideales.'), ('02 / RC', 'El capacitor se carga', ['R = 1 kΩ · C = 100 μF', 'τ = RC = 0,1 s'], 'En el circuito RC, la ley de mallas da R por C por la derivada de la tensión del capacitor, más esa tensión, igual a la entrada.'), ('03 / RL', 'La corriente aumenta', ['R = 10 Ω · L = 1 H', 'τ = L/R = 0,1 s'], 'En el circuito RL, la bobina limita la rapidez de cambio de la corriente. Con un escalón de un volt, el valor final es cero coma uno amperes.'), ('04 / RLC SERIE', 'Dos formas de almacenar energía', ['L y C intercambian energía.', 'R produce disipación.'], '¿Por qué puede oscilar la tensión del capacitor? En el RLC, el inductor y el capacitor intercambian energía. La resistencia disipa energía y modifica el amortiguamiento.'), ('05 / AMORTIGUAMIENTO', 'Tres regímenes', ['L = 100 mH · C = 100 μF', 'ξ = R/(2Lω₀)'], 'Para el mismo inductor y capacitor, cambiamos únicamente la resistencia. Con resistencia pequeña aparece sobreimpulso; la resistencia crítica elimina la oscilación y otra mayor vuelve lenta la respuesta.'), ('06 / CONCLUSIÓN', 'Medir y modelar', ['Una simulación ideal, no una medición.', 'Compará la respuesta y sus unidades.'], 'La constante de tiempo caracteriza los modelos de primer orden. En segundo orden se agregan la frecuencia natural y el amortiguamiento. Así podemos predecir un transitorio antes de construirlo.')]
t=np.linspace(0,.5,401);a=1-np.exp(-t/.1)
q=np.linspace(0,.04,401);L=.1;cap=1e-4;w=1/np.sqrt(L*cap)
def rlc(z):
    return signal.step(signal.TransferFunction([w*w],[1,2*z*w,w*w]),T=q)[1]
def scene_data(i):
 if i==1:return diagram([('Escalón de tensión','vᵢ = 1 V'),('RC / RL / RLC','Tres modelos dinámicos'),('Respuesta','vC o i según el circuito')],'Condiciones iniciales nulas')
 if i==2:return plot([series('vC(t)',t,a)],'Tiempo (s)','Tensión (V)','RC·dvC/dt + vC = vᵢ')
 if i==3:return plot([series('iL(t)',t,.1*a)],'Tiempo (s)','Corriente (A)','L·di/dt + Ri = vᵢ')
 if i==4:return diagram([('Fuente → R → L → C','Todos en una malla serie'),('Inductor','E = Li²/2'),('Capacitor','E = CvC²/2')],'Salida: tensión del capacitor')
 if i==5:return plot([series('ξ = 0,25',q,rlc(.25)),series('ξ = 1',q,rlc(1),A),series('ξ = 4',q,rlc(4),G)],'Tiempo (s)','Tensión (V)','ω₀ = 316,23 rad/s · Rcrít = 63,25 Ω')
 return plot([series('RC: vC/1 V',t,a),series('RL: iL/0,1 A',t,a,A)],'Tiempo (s)','Respuesta normalizada','A 5τ queda ≈ 0,7 % del error')
if __name__=='__main__':
 assert abs(a[-1]-(1-np.exp(-5)))<1e-14
 z=.25; wd=w*np.sqrt(1-z*z);exact=1-np.exp(-z*w*q)*(np.cos(wd*q)+z*w/wd*np.sin(wd*q))
 assert np.max(abs(exact-rlc(z)))<1e-10
 print('RC/RL analítico y RLC SciPy vs solución cerrada PASS')
