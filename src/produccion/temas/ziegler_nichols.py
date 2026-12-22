"""EP030: dos reglas de Ziegler–Nichols en una planta térmica ideal."""
from dataclasses import dataclass
from math import atan, cos, exp, pi, sin, sqrt

K, T, L = 2., 5., 1.  # °C/punto porcentual, s, s; alrededor del punto de operación
PASO = 5.             # puntos porcentuales de mando (ensayo abierto)


def escalon(t):
    """Respuesta incremental analítica a PASO desde cero."""
    return 0. if t<L else K*PASO*(1-exp(-(t-L)/T))


def limite():
    """Primera frecuencia con fase −π, fase estrictamente decreciente."""
    lo,hi=0.,pi/L
    for _ in range(70):
        w=(lo+hi)/2
        if L*w+atan(T*w)<pi: lo=w
        else: hi=w
    w=(lo+hi)/2
    return w,sqrt(1+(T*w)**2)/K,2*pi/w


WU,KU,PU=limite()


@dataclass(frozen=True)
class Ajuste:
    kp: float
    ti: float
    td: float

    @property
    def ki(self):
        return self.kp/self.ti

    @property
    def kd(self):
        return self.kp*self.td


CURVA = Ajuste(1.2*T/(K*L),2*L,L/2)
ULTIMA = Ajuste(.6*KU,.5*PU,PU/8)


def oscilacion(t):
    """Solución modal del lazo sólo P en la frontera: amplitud normalizada."""
    return cos(WU*t)


def respuesta(ajuste,dt=.005,duracion=50.):
    """Lazo incremental sin saturación: paso de consigna 1 °C, D sobre medida filtrada.

    PI(s) ideal y D/(1+s*Td/10); filtro por Euler implícito, integral
    por rectángulos previos, planta exacta por retención y retardo de L/dt.
    """
    dem=round(L/dt)
    if dem<1 or abs(dem*dt-L)>1e-12:
        raise ValueError("El retardo debe ser un número entero de pasos.")
    y=iy=d=yp=0.;us=[];ys=[];v=exp(-dt/T)
    rho=(ajuste.td/10)/(ajuste.td/10+dt)
    for n in range(round(duracion/dt)+1):
        ys.append(y)
        e=1-y
        d=rho*d+(1-rho)*(y-yp)/dt
        us.append(ajuste.kp*e+ajuste.ki*iy-ajuste.kd*d)
        iy+=dt*e
        yp=y
        y=v*y+(1-v)*K*(us[n-dem] if n>=dem else 0.)
    return ys


def mediciones(ys,dt=.005):
    fuera=[i for i,y in enumerate(ys) if abs(y-1)>.02]
    return max(ys), ((fuera[-1]+1)*dt if fuera and fuera[-1]+1<len(ys)
                     else (0. if not fuera else None))
