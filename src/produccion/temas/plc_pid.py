"""Modelo didáctico de horno y PID discreto; equivalente al ejemplo ST, no firmware."""
import numpy as np

def simular(ts=.1, duracion=180., consigna=80., ambiente=20., kp=3., ki=.25, kd=1.):
    if ts<=0 or duracion<=0: raise ValueError('Tiempo inválido')
    t=np.arange(0,duracion+ts/2,ts); pv=np.empty_like(t); u=np.empty_like(t)
    pv[0]=ambiente; integral=0.; anterior=pv[0]
    for k in range(len(t)):
        e=consigna-pv[k]; p=kp*e; d=-kd*(pv[k]-anterior)/ts
        candidato=integral+ki*e*ts; bruto=p+candidato+d
        if 0<=bruto<=100 or (bruto>100 and e<0) or (bruto<0 and e>0): integral=candidato
        u[k]=np.clip(p+integral+d,0,100); anterior=pv[k]
        if k+1<len(t): pv[k+1]=pv[k]+ts*((ambiente+1.0*u[k]-pv[k])/18.)
    return t,pv,u
