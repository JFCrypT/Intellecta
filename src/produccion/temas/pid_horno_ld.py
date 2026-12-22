"""Redes LD para EP029: modelo ejecutable de su conectividad, no firmware."""
from math import isfinite
from operator import add, ge, gt, le, lt, mul, sub, truediv

from .pid_horno import KD, KI, KP, TS

# Cada fila representa una operación habilitada en la tarea periódica.
PD = (
    ("SUB", "SP", "PV", "E"),
    ("MUL", "Kp", "E", "P"),
    ("SUB", "PVAnterior", "PV", "dPV"),
    ("MUL", "Kd", "dPV", "dNum"),
    ("DIV", "dNum", "Ts", "D"),
)
CANDIDATA = (
    ("MUL", "Ki", "E", "iVel"),
    ("MUL", "iVel", "Ts", "DeltaI"),
    ("ADD", "I", "DeltaI", "ICandidato"),
    ("ADD", "P", "ICandidato", "SumaC"),
    ("ADD", "SumaC", "D", "Bruta"),
)
# Serie dentro de cada rama; paralelo (OR) entre las tres ramas.
RAMAS = (
    (("GE", "Bruta", "0"), ("LE", "Bruta", "100")),
    (("GT", "Bruta", "100"), ("LT", "DeltaI", "0")),
    (("LT", "Bruta", "0"), ("GT", "DeltaI", "0")),
)
SALIDA = (
    ("ADD", "P", "I", "Suma"),
    ("ADD", "Suma", "D", "SinLimite"),
    ("LIMIT", "0", "SinLimite", "100", "U"),
    ("MOVE", "PV", "PVAnterior"),
)
ARITMETICA = {"SUB":sub,"MUL":mul,"DIV":truediv,"ADD":add,
              "LIMIT":lambda lo,v,hi:min(hi,max(lo,v)), "MOVE":lambda v:v}
COMPARA = {"GE":ge,"LE":le,"GT":gt,"LT":lt}


def evaluar_ld(sp,pv,pv_anterior=None,integral=0.,ts=TS,*,traza=False):
    """Resultado y memoria del mismo scan; con traza, variables visibles en LD."""
    if not isfinite(ts) or ts<=0:
        raise ValueError("Ts debe ser positivo y finito.")
    if pv_anterior is None:
        # Red de arranque antes de P/D: dos MOVE y bit Inicializado.
        pv_anterior,integral=pv,0.
    v={"SP":sp,"PV":pv,"PVAnterior":pv_anterior,"I":integral,"Ts":ts,
       "Kp":KP,"Ki":KI,"Kd":KD,"0":0.,"100":100.}
    def operaciones(rows):
        for op,*args,target in rows:
            v[target]=ARITMETICA[op](*(v[x] for x in args))
    operaciones(PD);operaciones(CANDIDATA)
    activa=any(all(COMPARA[op](v[a],v[b]) for op,a,b in rama) for rama in RAMAS)
    if activa:
        v["I"]=v["ICandidato"]
    operaciones(SALIDA)
    instruccion=(v["U"],v["P"],v["I"],v["D"],not activa)
    return (instruccion,v) if traza else instruccion
