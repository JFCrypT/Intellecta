import numpy as np
from scipy import signal
C='#0ed6c2';A='#ffc66a';G='#85de91';P='#ff829b'
def series(label,x,y,c=C,style='line'):return(label,np.asarray(x),np.asarray(y),c,style)
def plot(s,x,y,extra='',log=False):return('plot',s,x,y,extra,log)
def diagram(boxes,extra=''):return('diagram',boxes,extra)

TITLE='EP004 Filtro de Kalman'
SCENES=[('01 / ESTIMACIÓN', 'Medir no siempre es saber', ['El sensor mide con ruido.', 'El estado verdadero no es observable directamente.'], 'Imaginá un depósito cuyo nivel real es aproximadamente constante, pero el sensor oscila. ¿Cómo podés estimar el nivel sin seguir cada fluctuación de la medición?'), ('02 / MODELO', 'Un estado y una medición', ['xₖ = xₖ₋₁ + wₖ', 'zₖ = xₖ + vₖ'], 'El modelo escalar supone una evolución aleatoria lenta del nivel. La medición agrega ruido. Las varianzas Q y R representan incertidumbre del modelo y del sensor.'), ('03 / PREDICCIÓN', 'Primero: predecir', ['x̂⁻ = x̂ anterior', 'P⁻ = P anterior + Q'], 'Antes de incorporar la medición, se predice el nivel con el modelo. La incertidumbre aumenta con la varianza del proceso.'), ('04 / CORRECCIÓN', 'Combinar lo previsto y medido', ['K = P⁻/(P⁻+R)', 'x̂ = x̂⁻ + K(z − x̂⁻)'], 'La ganancia de Kalman pondera la innovación, que es la medición menos la predicción. Si el sensor es muy incierto, la ganancia disminuye.'), ('05 / RESULTADO', 'La estimación reduce el ruido', ['Medición y estimación calculadas.', 'El nivel verdadero es referencia simulada.'], 'El ciclo se repite con cada dato. En este ejemplo sintético la estimación resulta más cercana al nivel real que las mediciones individuales, sin usar datos futuros.'), ('06 / INCERTIDUMBRE', 'El filtro también estima el error', ['P = (1−K)P⁻', 'No es un filtro universal.'], 'La corrección reduce la covarianza de error. La calidad depende del modelo y las varianzas elegidas; con hipótesis equivocadas no podemos garantizar la estimación.')]
rng=np.random.default_rng(21);t=np.arange(61);true=np.ones(61)*5;z=true+rng.normal(0,.6,len(t))
Q=.01;R=.36
states=[];cov=[];gains=[];x=3.;p=1.
for m in z:
 pp=p+Q;k=pp/(pp+R);x=x+k*(m-x);p=(1-k)*pp
 states.append(x);cov.append(p);gains.append(k)
def scene_data(i):
 if i==1:return plot([series('Nivel real simulado',t,true),series('Medición z',t,z,A,'dots')],'Muestra k','Nivel (m)','Ruido de medición: σ = 0,6 m')
 if i==2:return diagram([('Estado xₖ','Modelo: xₖ = xₖ₋₁ + wₖ'),('Sensor','zₖ = xₖ + vₖ'),('Estimador','Q = 0,01 · R = 0,36 m²')],'Modelo escalar ilustrativo')
 if i==3:return diagram([('Estimación anterior','x̂ₖ₋₁, Pₖ₋₁'),('Predicción','x̂⁻ₖ = x̂ₖ₋₁'),('Incertidumbre','P⁻ₖ = Pₖ₋₁ + Q')],'No utiliza aún zₖ')
 if i==4:return diagram([('Innovación','eₖ = zₖ − x̂⁻ₖ'),('Ganancia','Kₖ = P⁻ₖ / (P⁻ₖ + R)'),('Corrección','x̂ₖ = x̂⁻ₖ + Kₖeₖ')],'Kₖ entre cero y uno en este ejemplo')
 if i==5:return plot([series('Real',t,true),series('Sensor',t,z,A,'dots'),series('Estimación',t,states,G)],'Muestra k','Nivel (m)',f'RMSE sensor {np.sqrt(np.mean((z-true)**2)):.2f} m · filtro {np.sqrt(np.mean((np.array(states)-true)**2)):.2f} m')
 return plot([series('Covarianza Pₖ',t,cov)],'Muestra k','Varianza (m²)','Q y R requieren identificación')
if __name__=='__main__':
 assert all(0<k<1 for k in gains);assert np.mean((np.array(states)-true)**2)<np.mean((z-true)**2)
 assert abs(cov[-1]-(-Q+np.sqrt(Q*Q+4*Q*R))/2)<1e-5
 print('Recurrencia escalar y solución estacionaria Riccati PASS; RMSE mejora en la realización simulada')
