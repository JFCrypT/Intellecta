"""Demostración animada de una tarea cíclica de PLC, sin hardware."""
from itertools import product
from pathlib import Path

from PIL import ImageDraw

from .revision import (AMBER, DIM, FPS, H, MUTED, TEAL, W, WHITE,
                       base, caja, cues, linea, progreso, txt, wrap)

GUION = Path(__file__).resolve().parents[3] / "episodes/EP021/produccion/guion.srt"
CUES = cues(GUION)
MINIMO_ESCENA = 4.8
DURATION = CUES[-1][1]
ST = "Luz := Pulsador AND Permiso;"
HEAD = (
    ("¿Cómo decide una máquina?", "Pulsador → control → luz"),
    ("Qué es un PLC", "Controlador lógico programable"),
    ("Un banco, tres señales", "Dos entradas digitales y una salida"),
    ("1 · Leer entradas", "Imagen de entradas: una copia lógica"),
    ("2 y 3 · Ejecutar y escribir", "La salida física se actualiza después"),
    ("Ladder: dos contactos", "Serie = ambas condiciones verdaderas"),
    ("La condición enciende la luz", "La bobina escribe la variable Luz"),
    ("Soltás el pulsador", "El cambio se aplica tras leerlo y evaluarlo"),
    ("Texto estructurado", "Misma condición con variables BOOL"),
    ("Dos lenguajes, una lógica", "Ladder (LD) y texto estructurado (ST)"),
    ("Un modelo didáctico", "Temporización real: equipo y configuración"),
    ("Probá las combinaciones", "¿Hay luz con pulsador 1 y permiso 0?"),
)
TRUTH = tuple((a, b, int(a and b)) for a, b in product((0, 1), repeat=2))
PHASES = ("1 · Entradas", "2 · Programa", "3 · Salidas")


def estado(i, p):
    """(entradas físicas, copia, salida calculada, salida física, fase).

    Los tiempos son una dramatización, no una medición de un dispositivo.
    """
    if i == 3:
        physical = (int(p >= .23), 1)
        sampled = (int(p >= .54), 1)
        return physical, sampled, 0, 0, 0
    if i == 7:
        physical = (int(p < .2), 1)
        stage = 0 if p < .55 else (1 if p < .84 else 2)
        sampled = (1, 1) if p < .5 else physical
        calculated = 1 if p < .72 else int(all(sampled))
        return physical, sampled, calculated, (1 if p < .84 else calculated), stage
    if i == 11:
        row = min(3, int(p * 4))
        a, b, _ = TRUTH[(0, 1, 3, 2)[row]]
        return (a, b), (a, b), int(a and b), int(a and b), 2
    phase = min(2, int(p * 3))
    physical = ((int(p > .23), 1) if i in (0, 2) else ((int(p > .5), 1) if i == 5 else (1, 1)))
    sampled = physical
    calculated = int(all(sampled)) if i != 4 or phase >= 1 else 0
    lamp = calculated if i != 4 or phase == 2 else 0
    return physical, sampled, calculated, lamp, phase


def _led(d, x, y, enabled, r=14):
    d.ellipse((x-r, y-r, x+r, y+r), fill=TEAL if enabled else DIM,
              outline=WHITE if enabled else MUTED, width=2)


def _arrow(d, x0, x1, y, color, p):
    linea(d, [(x0, y), (x1, y)], color, 5)
    d.polygon([(x1, y), (x1-15, y-9), (x1-15, y+9)], fill=color)
    x = x0 + (x1-x0-14) * (p % 1)
    d.ellipse((x-6, y-6, x+6, y+6), fill=WHITE)


def banco(d, physical, lamp, p):
    caja(d, (72, 488, 1000, 852), '#0B202B')
    # Cuerpo modular, regletas y luces de diagnóstico originales.
    d.rounded_rectangle((375, 552, 660, 778), 24, fill='#102D3A', outline=TEAL, width=3)
    for x in range(398, 643, 36):
        d.rounded_rectangle((x, 565, x+19, 581), 4, fill=DIM)
        d.rounded_rectangle((x, 747, x+19, 763), 4, fill=DIM)
    txt(d, (518, 640), "PLC", 58, WHITE, True, anchor='mm')
    txt(d, (518, 708), "CPU + E/S", 28, MUTED, anchor='mm')
    for ix, (label, on) in enumerate(zip(("Pulsador", "Permiso"), physical)):
        y = 604 + ix*124
        _led(d, 286, y, on)
        txt(d, (120, y-55), label, 29, WHITE, True)
        txt(d, (120, y-3), "1 · Activo" if on else "0 · Inactivo", 25, MUTED)
        _arrow(d, 309, 373, y, TEAL if on else DIM, p + ix*.36)
    _arrow(d, 663, 777, 659, TEAL if lamp else DIM, p)
    if lamp:
        for offset in (24, 38, 52):
            r = 59 + offset
            d.ellipse((844-r, 650-r, 844+r, 650+r), outline='#275D54', width=2)
    _led(d, 844, 650, lamp, 51)
    txt(d, (844, 767), "Luz encendida" if lamp else "Luz apagada", 27, WHITE, True, anchor='mm')
    txt(d, (120, 813), "BANCO DIDÁCTICO  /  E/S DIGITALES", 21, MUTED)


def scan(d, stage, sample, value, lamp, p, y=905):
    for j, (label, data) in enumerate(zip(PHASES,
            (f"P={sample[0]} · Perm={sample[1]}", f"Luz lógica = {value}", f"Luz física = {lamp}"))):
        x = 72+j*315
        color = TEAL if j == stage else MUTED
        caja(d, (x, y, x+290, y+176), '#0B202B')
        txt(d, (x+22, y+28), label, 30, color, True)
        txt(d, (x+22, y+92), data, 26, WHITE)
        if j == stage:
            linea(d, [(x+22, y+145), (x+22+246*(p*3%1), y+145)], TEAL, 6)


def ladder(d, sample, y=911):
    a, b = sample
    caja(d, (72, y, 1000, y+294), '#0B202B')
    txt(d, (102, y+22), "LADDER  /  Contactos normalmente abiertos", 29, TEAL, True)
    cy = y+168
    for x in (139, 928):
        linea(d, [(x, cy-64), (x, cy+72)], MUTED, 6)
    for x0, x1, on in ((139, 288, 1), (337, 510, a), (560, 741, a and b), (811, 928, a and b)):
        linea(d, [(x0, cy), (x1, cy)], TEAL if on else DIM, 5)
    for x, label, on in ((312, "Pulsador", a), (535, "Permiso", b)):
        txt(d, (x, cy-78), label, 29, WHITE, True, anchor='mm')
        for xx in (x-24, x+24):
            linea(d, [(xx, cy-36), (xx, cy+36)], TEAL if on else MUTED, 6)
        if on:
            linea(d, [(x-24, cy), (x+24, cy)], TEAL, 5)
        txt(d, (x, cy+65), str(on), 29, TEAL if on else MUTED, anchor='mm')
    color = TEAL if a and b else MUTED
    d.arc((741, cy-40, 811, cy+40), 118, 242, fill=color, width=5)
    d.arc((741, cy-40, 811, cy+40), 298, 62, fill=color, width=5)
    txt(d, (776, cy-78), "Luz", 29, WHITE, True, anchor='mm')
    txt(d, (776, cy+65), str(int(a and b)), 29, color, anchor='mm')


def code(d, t, y=915):
    caja(d, (72, y, 1000, y+280), '#0B202B')
    txt(d, (106, y+31), "ST  /  Asignación booleana", 29, TEAL, True)
    txt(d, (106, y+102), ST, 41, WHITE, True)
    if t % 1 < .5:
        linea(d, [(106, y+158), (790, y+158)], TEAL, 3)
    txt(d, (106, y+207), "Entradas: Pulsador, Permiso  ·  Salida: Luz", 30, MUTED)


def verdad(d, selected, y=913):
    for j, label in enumerate(("Pulsador", "Permiso", "Luz")):
        txt(d, (225+j*290, y+10), label, 33, TEAL, True, anchor='mm')
    for j, row in enumerate(TRUTH):
        yy = y+49+j*71
        caja(d, (91, yy, 977, yy+56), '#17413F' if row[:2] == selected else '#0B202B')
        for k, v in enumerate(row):
            txt(d, (225+k*290, yy+28), str(v), 31, WHITE, True, anchor='mm')


def frame(t, *, credito_musica=None, fuente_musica=None, licencia_musica=None):
    t = float(t)
    i = max(0, min(len(CUES)-1, int(t//6)))
    p = max(0., min(.999999, t/6-i))
    physical, sample, value, lamp, stage = estado(i, p)
    im = base("EP. 021", "21 / AUTOMATIZACIÓN", *HEAD[i], CUES[i][2])
    d = ImageDraw.Draw(im)
    banco(d, physical, lamp, p*2)
    if i in (5, 6):
        ladder(d, sample)
    elif i == 8:
        code(d, t)
    elif i == 9:
        ladder(d, sample, y=869)
        txt(d, (103, 1211), "ST: " + ST, 38, WHITE, True)
    elif i == 11:
        verdad(d, sample)
    else:
        scan(d, 0 if i == 3 else stage, sample, value, lamp, p)
        if i == 7:
            txt(d, (103, 1160), "La luz no cambia antes de actualizar la salida.", 31, AMBER, True)
        if i == 10:
            txt(d, (103, 1160), "Modelo cíclico ≠ función de seguridad", 35, AMBER, True)
    if i == len(CUES)-1 and credito_musica:
        credit = [f"Música: {credito_musica}", "Fragmento adaptado a la mezcla"]
        credit.extend(url for url in (fuente_musica, licencia_musica) if url)
        lines = [line for part in credit for line in wrap(part, 880, 30)]
        for j, line in enumerate(lines):
            txt(d, (72, 1242+j*31), line, 30, WHITE)
    progreso(d, max(0., t), DURATION)
    return im
