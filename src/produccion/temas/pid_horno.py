"""Lazo PID discreto sobre un modelo de horno industrial de primer orden, sin hardware."""
from dataclasses import dataclass
from math import exp, isfinite

TS = .5
TAU = 18.
AMBIENTE = 20.
CONSIGNA = 80.
GANANCIA_TERMICA = 1.  # °C por punto porcentual de potencia, modelo ideal
KP, KI, KD = 3., .25, 1.
DURACION = 150.


@dataclass(frozen=True)
class Muestra:
    t: float
    temperatura: float
    salida: float
    p: float
    i: float
    d: float
    i_pausada: bool


def paso_pid(pv, pv_ant, integral, sp, ts=TS, *, anti=True):
    """Rectángulo para I, diferencia de medición para D y límite [0,100]."""
    if not isfinite(ts) or ts <= 0:
        raise ValueError("El período de muestreo debe ser positivo y finito.")
    e = sp - pv
    p = KP * e
    d = -KD * (pv - pv_ant) / ts
    delta_i = KI * e * ts
    candidato = integral + delta_i
    bruto = p + candidato + d
    incrementar = not anti or 0 <= bruto <= 100 or (bruto > 100 and delta_i < 0) or (bruto < 0 and delta_i > 0)
    integral = candidato if incrementar else integral
    u = min(100., max(0., p + integral + d))
    return u, p, integral, d, not incrementar


def simular(anti=True, ts=TS, fin=DURACION, sp=CONSIGNA):
    """Evolución exacta de la planta lineal para salida mantenida entre muestras."""
    if not isfinite(ts) or ts <= 0 or not isfinite(fin) or fin < ts or not isfinite(sp):
        raise ValueError("Tiempo y consigna deben ser finitos; fin debe cubrir al menos una muestra.")
    decay = exp(-ts / TAU)
    pv = anterior = AMBIENTE
    integral = 0.
    rows = []
    for k in range(int(fin / ts) + 1):
        u, p, integral, d, pausada = paso_pid(pv, anterior, integral, sp, ts, anti=anti)
        rows.append(Muestra(k * ts, pv, u, p, integral, d, pausada))
        anterior = pv
        equilibrio = AMBIENTE + GANANCIA_TERMICA * u
        pv = equilibrio + (pv - equilibrio) * decay
    return tuple(rows)
