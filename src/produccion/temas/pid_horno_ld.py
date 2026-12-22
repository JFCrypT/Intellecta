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
# Comparadores numéricos alimentan bobinas BOOL. La salida analógica es un REAL.
BANDERAS = (
    ("GT", "Ts", "0", "MuestraOK"),
    ("GT", "Bruta", "100", "LimAlta"),
    ("LT", "Bruta", "0", "LimBaja"),
    ("LT", "DeltaI", "0", "DeltaNeg"),
    ("GT", "DeltaI", "0", "DeltaPos"),
)
# True en la segunda columna significa contacto NC (niega el bit).
CONTACTOS = (
    (("LimAlta", True), ("LimBaja", True)),
    (("LimAlta", False), ("DeltaNeg", False)),
    (("LimBaja", False), ("DeltaPos", False)),
)


def banderas_y_permiso(v):
    """Comparadores, contactos en serie/paralelo y bobina no retentiva."""
    for op,a,b,flag in BANDERAS:
        v[flag]=COMPARA[op](v[a],v[b])
    v["PuedeIntegrar"]=v["MuestraOK"] and any(
        all(bool(v[flag]) != nc for flag,nc in rama) for rama in CONTACTOS
    )
    return v["PuedeIntegrar"]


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
    activa=banderas_y_permiso(v)
    if activa:
        v["I"]=v["ICandidato"]
    operaciones(SALIDA)
    instruccion=(v["U"],v["P"],v["I"],v["D"],not activa)
    return (instruccion,v) if traza else instruccion
