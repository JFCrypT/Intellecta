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
ST = "Valvula := Solicitud AND NivelOK;"
NIVEL_LIMITE = .73
LED_ON = '#9AF3AE'
LED_OFF = '#3C4A51'
HEAD = (
    ("¿Cómo decide una máquina?", "PLC → válvula → tanque"),
    ("Qué es un PLC", "Controlador lógico programable"),
    ("Un tanque, tres señales", "Pulsador y sensor de nivel → válvula"),
    ("1 · Leer entradas", "Imagen de entradas: una copia lógica"),
    ("2 y 3 · Ejecutar y escribir", "La salida física se actualiza después"),
    ("Ladder: dos contactos", "Serie = ambas condiciones verdaderas"),
    ("El agua empieza a entrar", "La bobina escribe la variable Válvula"),
    ("El nivel llega al límite", "La válvula cierra al actualizar la salida"),
    ("Texto estructurado", "Misma condición con variables BOOL"),
    ("Dos lenguajes, una lógica", "Ladder (LD) y texto estructurado (ST)"),
    ("Un modelo didáctico", "Temporización real: equipo y configuración"),
    ("Probá las combinaciones", "¿Abre con solicitud 1 y nivel OK 0?"),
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
        physical = (1, int(p < .2))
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
    valve = calculated if i != 4 or phase == 2 else 0
    return physical, sampled, calculated, valve, phase


def nivel_tanque(i, p, physical, valve):
    """Nivel normalizado ilustrativo; no modela caudal real ni seguridad."""
    if i == 7:
        # El sensor conmuta en p=.2; sigue entrando agua hasta escribir DO0.
        return NIVEL_LIMITE + .05 * (min(p, .84) - .2)
    if not physical[1]:
        return .78
    start = {0: .23, 2: .23, 4: 2/3, 5: .5, 11: .5}.get(i, 0)
    return .34 + (.19 * max(0., p-start) if valve else 0.)


def _ojo(d, x, y, on, r=8):
    d.ellipse((x-r-2, y-r-2, x+r+2, y+r+2), fill='#151F25')
    d.ellipse((x-r, y-r, x+r, y+r), fill=LED_ON if on else LED_OFF,
              outline='#C9FFDC' if on else '#667982', width=1)
    if on:
        d.ellipse((x-3, y-4, x+1, y), fill='#F0FFF4')


def _cable(d, pts, on):
    linea(d, pts, '#071319', 13)
    linea(d, pts, '#72D8B8' if on else '#586E7B', 7)


def _terminal(d, x, y):
    d.rounded_rectangle((x-14, y-15, x+14, y+15), 5, fill='#213139',
                        outline='#657B87', width=2)
    d.ellipse((x-8, y-8, x+8, y+8), fill='#BEC9CC', outline='#53646A', width=2)
    linea(d, [(x-5, y+4), (x+5, y-4)], '#485960', 2)


def _equipo_plc(d, physical, valve):
    # Riel DIN, tapa biselada y espalda en perspectiva.
    d.rounded_rectangle((344, 637, 739, 696), 5, fill='#647881', outline='#9AADAF', width=2)
    linea(d, [(348, 646), (735, 646)], '#B1BEC0', 3)
    linea(d, [(348, 686), (735, 686)], '#314A53', 4)
    for x in (350, 728):
        d.rounded_rectangle((x, 659, x+8, 674), 3, fill='#182B34')
    d.rounded_rectangle((389, 558, 726, 781), 19, fill='#08161F')
    d.polygon([(367, 551), (392, 526), (694, 526), (719, 547), (695, 565)],
              fill='#ADBFC5', outline='#D5E1E4', width=2)
    d.polygon([(691, 549), (719, 547), (719, 752), (691, 772)],
              fill='#647983', outline='#94A9B0', width=2)
    for y in range(577, 735, 20):
        linea(d, [(699, y+3), (714, y-2)], '#415660', 2)
    d.rounded_rectangle((365, 548, 694, 770), 16, fill='#B8C7CA',
                        outline='#E1EBED', width=2)
    d.rounded_rectangle((373, 555, 686, 762), 12, outline='#82969F', width=2)
    for x in (383, 678):
        for y in (566, 750):
            d.ellipse((x-4, y-4, x+4, y+4), fill='#465A63', outline='#E1EBED')
    # Regletas de E/S separadas de la CPU; pin físico y LED no son el bit copiado.
    for bounds in ((382, 582, 466, 734), (607, 582, 679, 734)):
        d.rounded_rectangle(bounds, 8, fill='#374D57', outline='#657E88', width=2)
    d.rounded_rectangle((470, 575, 603, 742), 8, fill='#152D37',
                        outline='#5C7781', width=2)
    for x, label in ((424, 'DI'), (643, 'DO')):
        txt(d, (x, 598), label, 23, '#D6ECF1', True, anchor='mm')
    txt(d, (537, 608), 'PLC', 39, WHITE, True, anchor='mm')
    txt(d, (537, 639), 'CPU', 21, '#AAC4CD', True, anchor='mm')
    for x, tag, on in ((490, 'PWR', True), (536, 'RUN', True), (581, 'ERR', False)):
        _ojo(d, x, 673, on, 7)
        txt(d, (x, 697), tag, 15, '#DEF0F3', True, anchor='mm')
    for x in range(483, 594, 16):
        d.rounded_rectangle((x, 725, x+10, 729), 2, fill='#4D6872')
    for y, tag, on in ((631, 'DI0', physical[0]), (708, 'DI1', physical[1])):
        _terminal(d, 399, y)
        _ojo(d, 445, y, on)
        txt(d, (434, y+24), tag, 16, WHITE, True, anchor='mm')
    _terminal(d, 662, 666)
    _ojo(d, 627, 666, valve)
    txt(d, (640, 695), 'DO0', 16, WHITE, True, anchor='mm')


def _tanque(d, valve, level, p):
    # La línea turquesa continua es señal eléctrica; el caño azul es agua.
    txt(d, (873, 530), 'Válvula abierta' if valve else 'Válvula cerrada',
        24, WHITE, True, anchor='mm')
    linea(d, [(782, 568), (894, 568), (894, 609)], '#4C6570', 17)
    linea(d, [(782, 568), (894, 568), (894, 609)], '#31B7E4' if valve else '#859DA5', 8)
    d.rounded_rectangle((819, 543, 846, 559), 3, fill='#536F7B', outline='#96AAB1', width=2)
    c = '#68D9C2' if valve else '#A9BDC5'
    d.polygon([(812, 555), (832, 568), (812, 581)], fill='#24444D', outline=c, width=2)
    d.polygon([(852, 555), (832, 568), (852, 581)], fill='#24444D', outline=c, width=2)
    d.rounded_rectangle((781, 610, 967, 782), 21, fill='#132F40', outline='#BED2D9', width=4)
    d.rounded_rectangle((789, 619, 959, 773), 14, outline='#4E6F7B', width=2)
    y = round(762-135*level)
    d.rounded_rectangle((795, y, 953, 768), 7, fill='#1C7799')
    linea(d, [(802, y+2), (946, y+2)], '#55CEF0', 4)
    sy = round(762-135*NIVEL_LIMITE)
    for x in range(794, 955, 14):
        linea(d, [(x, sy), (x+7, sy)], '#FFD186', 2)
    d.rounded_rectangle((950, sy-8, 968, sy+8), 3, fill='#DAAE64', outline='#FFE4A7', width=2)
    txt(d, (800, sy-24), 'Límite', 17, '#FFE3A9', True)
    for dy in (34, 53, 72, 103, 123):
        linea(d, [(943, 621+dy), (953, 621+dy)], '#ACD0DB', 2)
    # El chorro desaparece al desactivar físicamente la salida, no al copiar DI1.
    if valve:
        for k in range(3):
            j = 624 + int(((p*3+k/3) % 1)*max(1, y-630))
            linea(d, [(894, j), (894, j+6)], '#67D7FB', 4)
    for x in (812, 936):
        d.rounded_rectangle((x-7, 779, x+7, 790), 3, fill='#708E9B')
    txt(d, (874, 812), 'Tanque de agua', 23, WHITE, True, anchor='mm')


def banco(d, physical, valve, level, p):
    caja(d, (72, 488, 1000, 852), '#0B202B')
    for idx, (label, on) in enumerate(zip(('Solicitud', 'Nivel OK'), physical)):
        y = (631, 708)[idx]
        txt(d, (96, y-37), label, 28, WHITE, True)
        state = (('1 · Llenar' if on else '0 · Reposo') if idx == 0
                 else ('1 · Permite' if on else '0 · Sin permiso'))
        txt(d, (96, y+3), state, 22, '#ADE2D5' if on else MUTED)
        _cable(d, [(286, y), (398, y)], on)
        d.rounded_rectangle((240, y-25, 287, y+25), 7,
                            fill='#364E58', outline='#93AAB3', width=2)
        _ojo(d, 264, y, on, 13)
    _cable(d, [(661, 666), (751, 666), (751, 552), (819, 552)], valve)
    _equipo_plc(d, physical, valve)
    _tanque(d, valve, level, p)
    txt(d, (96, 812), 'MODELO DIDÁCTICO  /  E/S DIGITALES', 22, MUTED)


def scan(d, stage, sample, value, valve, p, y=905):
    for j, (label, data) in enumerate(zip(PHASES,
            (f"SOL={sample[0]} · Nivel OK={sample[1]}", f"Válvula lógica = {value}", f"Válvula física = {valve}"))):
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
    for x, label, on in ((312, "Solicitud", a), (535, "Nivel OK", b)):
        txt(d, (x, cy-78), label, 29, WHITE, True, anchor='mm')
        for xx in (x-24, x+24):
            linea(d, [(xx, cy-36), (xx, cy+36)], TEAL if on else MUTED, 6)
        if on:
            linea(d, [(x-24, cy), (x+24, cy)], TEAL, 5)
        txt(d, (x, cy+65), str(on), 29, TEAL if on else MUTED, anchor='mm')
    color = TEAL if a and b else MUTED
    d.arc((741, cy-40, 811, cy+40), 118, 242, fill=color, width=5)
    d.arc((741, cy-40, 811, cy+40), 298, 62, fill=color, width=5)
    txt(d, (776, cy-78), "Válvula", 29, WHITE, True, anchor='mm')
    txt(d, (776, cy+65), str(int(a and b)), 29, color, anchor='mm')


def code(d, t, y=915):
    caja(d, (72, y, 1000, y+280), '#0B202B')
    txt(d, (106, y+31), "ST  /  Asignación booleana", 29, TEAL, True)
    txt(d, (106, y+102), ST, 37, WHITE, True)
    if t % 1 < .5:
        linea(d, [(106, y+158), (790, y+158)], TEAL, 3)
    txt(d, (106, y+207), "BOOL: Solicitud, NivelOK y Valvula", 30, MUTED)


def verdad(d, selected, y=913):
    for j, label in enumerate(("Solicitud", "Nivel OK", "Válvula")):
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
    physical, sample, value, valve, stage = estado(i, p)
    im = base("EP. 021", "21 / AUTOMATIZACIÓN", *HEAD[i], CUES[i][2])
    d = ImageDraw.Draw(im)
    banco(d, physical, valve, nivel_tanque(i, p, physical, valve), p)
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
        scan(d, 0 if i == 3 else stage, sample, value, valve, p)
        if i == 7:
            txt(d, (103, 1160), "La válvula no cambia antes de actualizar la salida.", 31, AMBER, True)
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
