import numpy as np
from scipy import signal
C='#0ed6c2';A='#ffc66a';G='#85de91';P='#ff829b'
def series(label,x,y,c=C,style='line'):return(label,np.asarray(x),np.asarray(y),c,style)
def plot(s,x,y,extra='',log=False):return('plot',s,x,y,extra,log)
def diagram(boxes,extra=''):return('diagram',boxes,extra)

TITLE='EP034 Álgebra de bloques'
SCENES=[('01 / CONTROL', 'De muchos bloques a uno', ['Objetivo: M(s) = C(s)/R(s).', 'Condiciones iniciales nulas.'], 'Un diagrama de bloques representa el flujo de señales de un sistema. Reducirlo no elimina la dinámica: conserva la transferencia entre referencia y salida.'), ('02 / CONEXIÓN SERIE', 'Multiplicar transferencias', ['G₁ = 2/(s+1) · G₂ = 3', 'G = G₁G₂ = 6/(s+1)'], 'En cascada, la salida del primer bloque entra al segundo. Por eso el producto representa el efecto total de los dos bloques.'), ('03 / REALIMENTACIÓN', 'Cerrar el lazo', ['H = 1 · E = R − C', 'C = G(R − C)'], 'Ahora introducimos realimentación negativa unitaria. La salida retorna al sumador y se resta de la referencia. El error cambia dinámicamente.'), ('04 / REDUCIR', 'Aplicar la regla del lazo', ['M = G/(1+GH)', 'M = 6/(s+7)'], 'Despejando C sobre R obtenemos seis sobre ese más siete. Con numeradores y denominadores explícitos, se utiliza la misma regla de reducción de lazo cerrado.'), ('05 / VERIFICACIÓN', 'Dos modelos, una respuesta', ['Lazo completo y equivalente.', 'Las curvas coinciden.'], 'El sistema equivalente obtiene la misma respuesta a un escalón unitario que el modelo original. La transferencia conserva la relación entrada salida, no cada señal interna.'), ('06 / SIGNOS', 'El signo importa', ['Negativa: denominador DG·DH+NG·NH', 'Positiva: denominador DG·DH−NG·NH'], 'Cambiando el sumador a positivo se modifica el denominador, e incluso puede surgir inestabilidad. Por eso siempre verificamos los signos, polos y condiciones del sistema.')]
from scipy.integrate import solve_ivp
t=np.linspace(0,3,401);exact=6/7*(1-np.exp(-7*t));numeric=solve_ivp(lambda t,c:[6*(1-c[0])-c[0]],(0,3),[0],t_eval=t,rtol=1e-10,atol=1e-12).y[0]
def scene_data(i):
 if i==1:return diagram([('R(s)','Referencia'),('Sistema dinámico','M(s)'),('C(s)','Salida')],'Transferencia externa C(s)/R(s)')
 if i==2:return diagram([('Entrada R','G₁ = 2/(s+1)'),('Señal intermedia','G₂ = 3'),('Salida C','G = 6/(s+1)')],'C/R = G₁G₂')
 if i==3:return diagram([('Sumador','E = R − C'),('Bloque directo','C = GE'),('Retorno unitario','H = 1')],'C = G(R − C)')
 if i==4:return diagram([('Lazo negativo','M = NG·DH/(DG·DH + NG·NH)'),('Sustituir','NG=6 · DG=s+1 · NH=DH=1'),('Equivalente','M = 6/(s+7)')],'H = 1')
 if i==5:return plot([series('Modelo diferencial original',t,numeric),series('Transferencia reducida',t,exact,A)],'Tiempo (s)','C(t)','Superposición de respuestas')
 return diagram([('Negativa','M = NG·DH/(DG·DH + NG·NH)'),('Positiva','M = NG·DH/(DG·DH − NG·NH)'),('Ejemplo positivo','M = 6/(s−5) → polo inestable')],'Cuidar signos del sumador')
if __name__=='__main__':
 assert np.max(abs(exact-numeric))<1e-8
 assert np.roots([1,7])[0]<0 and np.roots([1,-5])[0]>0
 print('Reducción diferencial original vs transferencia PASS; polos ± verificados')
