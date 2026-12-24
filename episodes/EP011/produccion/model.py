import numpy as np
from scipy import signal
C='#0ed6c2';A='#ffc66a';G='#85de91';P='#ff829b'
def series(label,x,y,c=C,style='line'):return(label,np.asarray(x),np.asarray(y),c,style)
def plot(s,x,y,extra='',log=False):return('plot',s,x,y,extra,log)
def diagram(boxes,extra=''):return('diagram',boxes,extra)

TITLE='EP011 Laplace en un circuito'
SCENES=[('01 / ECUACIÓN DIFERENCIAL', 'Resolver sin integrar la EDO', ['Pasar de tiempo a dominio s', 'y regresar al tiempo.'], 'La transformada de Laplace permite resolver modelos diferenciales mediante operaciones algebraicas. Apliquémosla a un circuito RC sometido a un escalón.'), ('02 / MODELO', 'La ley de mallas', ['RC·dvC/dt + vC = vᵢ', 'R = 1 kΩ · C = 100 μF'], 'La entrada es un volt y el capacitor está descargado inicialmente. La corriente depende de la derivada de su tensión. Así obtenemos una ecuación diferencial de primer orden.'), ('03 / TRANSFORMAR', 'La derivada se vuelve algebraica', ['ℒ{dvC/dt} = sVC(s) − vC(0⁻)', 'Condición inicial nula.'], 'Transformamos cada término. La derivada se convierte en ese por la transformada menos el valor inicial. En nuestro ejemplo, ese segundo término vale cero.'), ('04 / DESPEJAR', 'Resolver Vc(s)', ['VC(s) = 1/[s(1+0,1s)]', 'H(s) = 1/(1+0,1s)'], 'Ahora despejamos la salida algebraicamente. La entrada escalón se transforma en uno sobre ese. La transferencia del circuito separa el comportamiento dinámico de la entrada.'), ('05 / REGRESAR', 'Fracciones parciales', ['VC(s) = 1/s − 1/(s+10)', 'vC(t) = 1 − e⁻¹⁰ᵗ'], 'La descomposición en fracciones parciales permite aplicar pares elementales. Al invertir Laplace resulta una constante menos una exponencial decreciente.'), ('06 / COMPROBAR', 'La solución predice el transitorio', ['vC(0) = 0 · vC(∞) = 1 V', 'τ = 0,1 s'], 'Comprobamos valores inicial, final y constante de tiempo. Al cabo de una constante de tiempo la tensión llega al sesenta y tres por ciento. La transformada nos ahorró resolver la diferencial directamente.')]
t=np.linspace(0,.5,401);out=1-np.exp(-10*t)
def scene_data(i):
 if i==1:return diagram([('Tiempo','Ecuación diferencial'),('Laplace','Ecuación algebraica en s'),('Transformada inversa','Respuesta temporal')],'Ejemplo: RC serie, salida vC')
 if i==2:return diagram([('Fuente','Escalón 1 V'),('R y C en serie','R = 1000 Ω · C = 100 μF'),('Ley de mallas','0,1·dvC/dt + vC = 1')],'vC(0⁻)=0 V')
 if i==3:return diagram([('Derivada','ℒ{vC′} = sVC(s) − vC(0⁻)'),('Entrada escalón','ℒ{1} = 1/s'),('Ecuación','(0,1s+1) VC(s) = 1/s')],'vC(0⁻) = 0')
 if i==4:return diagram([('Transferencia','H(s) = VC/Vi = 1/(1+0,1s)'),('Salida','VC(s) = H(s) · 1/s')],'Condiciones iniciales nulas')
 if i==5:return diagram([('Fracciones parciales','VC(s) = 1/s − 1/(s+10)'),('Inversa','vC(t) = 1 − exp(−10t)')],'t ≥ 0')
 return plot([series('vC(t)',t,out),series('τ: 63,2 %',[.1],[1-np.exp(-1)],A,'dots')],'Tiempo (s)','Tensión (V)','τ = 0,1 s · valor final 1 V')
if __name__=='__main__':
 _,ref=signal.step(signal.TransferFunction([1],[.1,1]),T=t);assert np.max(abs(ref-out))<1e-12
 for s in (1,2,5,10):assert abs(1/(s*(1+.1*s))-(1/s-1/(s+10)))<1e-14
 print('Fracciones parciales y respuesta SciPy PASS')
