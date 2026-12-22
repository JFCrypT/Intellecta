"""Demostración animada de una tarea cíclica de PLC, sin hardware."""
from pathlib import Path

from PIL import ImageDraw

from .revision import (AMBER, DIM, FPS, H, MUTED, TEAL, W, WHITE,
                       base, caja, cues, linea, progreso, txt, wrap)

GUION = Path(__file__).resolve().parents[3] / "episodes/EP021/produccion/guion.srt"
CUES = cues(GUION)
MINIMO_ESCENA = 4.8
DURATION = CUES[-1][1]
ST = "Valvula := NOT NivelAlto AND (NivelBajo OR Valvula);"
NIVEL_MIN, NIVEL_MAX = .27, .73
LED_ON = '#9AF3AE'
LED_OFF = '#3C4A51'
HEAD = (
    ("¿Cómo decide una máquina?", "PLC → válvula → tanque"),
    ("Qué es un PLC", "Controlador lógico programable"),
    ("Dos sensores, una válvula", "Llenado automático con nivel mínimo y máximo"),
    ("1 · Leer entradas", "Imagen de entradas: una copia lógica"),
    ("2 y 3 · Ejecutar y escribir", "La salida física se actualiza después"),
    ("Ladder: arranque y memoria", "Nivel bajo o memoria; nivel alto corta"),
    ("El llenado se mantiene", "Entre sensores decide el estado anterior"),
    ("El nivel llega al máximo", "La válvula cierra al actualizar la salida"),
    ("Texto estructurado", "Misma condición con variables BOOL"),
    ("Dos lenguajes, una lógica", "Ladder (LD) y texto estructurado (ST)"),
    ("Un modelo didáctico", "Temporización real: equipo y configuración"),
    ("Tres niveles, una memoria", "Entre sensores: ¿qué pasa si estaba cerrada?"),
)
# Zona física, nivel ilustrativo, salida retenida antes del scan.
CASOS = (("Bajo", .18, 0), ("Entre", .49, 1), ("Alto", .81, 1), ("Entre", .49, 0))
PHASES = ("1 · Entradas", "2 · Programa", "3 · Salidas")


def sensores(level):
    """(NivelBajo, NivelAlto); ambos verdaderos no son un nivel físico."""
    return int(level < NIVEL_MIN), int(level >= NIVEL_MAX)


def calcular(low, high, previous):
    """Orden de llenar con corte prioritario al máximo y memoria entre sensores."""
    return int(not high and (low or previous))


def nivel_tanque(i, p):
    """Trayectorias ilustrativas por escena, no un cálculo de caudal real."""
    if i in (0, 2, 5):
        return .17 + .27*p
    if i == 3:
        return NIVEL_MIN + .12*(.23-p)
    if i == 4:
        return .17 + .18*max(0., p-2/3)
    if i == 7:
        return NIVEL_MAX + .065*(min(p, .84)-.2)
    if i == 11:
        return CASOS[min(3, int(p*4))][1]
    return .40 + .22*p if i in (1, 6, 8) else .50


def estado_previo(i, p):
    if i == 11:
        return CASOS[min(3, int(p*4))][2]
    if i in (3, 4, 9, 10):
        return 0
    if i in (0, 2, 5):
        return int(p >= .18)
    return 1


def estado(i, p):
    """E/S físicas, copia de entradas, orden lógica, DO físico y fase mostrada."""
    physical = sensores(nivel_tanque(i, p))
    previous = estado_previo(i, p)
    if i == 3:  # El descenso cruza el mínimo antes de la lectura.
        sample = physical if p >= .54 else (0, 0)
        return physical, sample, 0, 0, 0
    if i == 7:  # Alcanzar el máximo no escribe la salida en el mismo instante.
        stage = 0 if p < .55 else (1 if p < .84 else 2)
        sample = physical if p >= .50 else (0, 0)
        value = calcular(*sample, previous) if p >= .72 else previous
        return physical, sample, value, value if p >= .84 else previous, stage
    stage = 2 if i == 11 else min(2, int(p*3))
    value = calcular(*physical, previous) if i != 4 or stage >= 1 else previous
    return physical, physical, value, value if i != 4 or stage == 2 else previous, stage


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
    for threshold, name, active in ((NIVEL_MAX, 'Máximo', level >= NIVEL_MAX),
                                    (NIVEL_MIN, 'Mínimo', level < NIVEL_MIN)):
        sy = round(762-135*threshold)
        for x in range(794, 955, 14):
            linea(d, [(x, sy), (x+7, sy)], '#FFD186', 2)
        d.rounded_rectangle((950, sy-8, 968, sy+8), 3,
                            fill=LED_ON if active else '#647780', outline='#DCF7F5', width=2)
        txt(d, (800, sy-25), name, 17, '#FFE3A9', True)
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
    for idx, (label, on) in enumerate(zip(('Nivel bajo', 'Nivel alto'), physical)):
        y = (631, 708)[idx]
        txt(d, (96, y-37), label, 28, WHITE, True)
        state = '1 · Detectado' if on else '0 · No activo'
        txt(d, (96, y+3), state, 22, '#ADE2D5' if on else MUTED)
        _cable(d, [(286, y), (398, y)], on)
        # Símbolo de sensor de nivel, no un mando manual.
        d.polygon([(244, y-13), (271, y-13), (281, y), (271, y+13), (244, y+13)],
                  fill='#365461', outline='#9CBBCA', width=2)
        _ojo(d, 261, y, on, 6)
    _cable(d, [(661, 666), (751, 666), (751, 552), (819, 552)], valve)
    _equipo_plc(d, physical, valve)
    _tanque(d, valve, level, p)
    txt(d, (96, 812), 'MODELO DIDÁCTICO  /  E/S DIGITALES', 22, MUTED)


def scan(d, stage, sample, value, valve, p, y=905):
    for j, (label, data) in enumerate(zip(PHASES,
            (f"Bajo={sample[0]} · Alto={sample[1]}", f"Válvula lógica = {value}", f"Válvula física = {valve}"))):
        x = 72+j*315
        color = TEAL if j == stage else MUTED
        caja(d, (x, y, x+290, y+176), '#0B202B')
        txt(d, (x+22, y+28), label, 30, color, True)
        txt(d, (x+22, y+92), data, 26, WHITE)
        if j == stage:
            linea(d, [(x+22, y+145), (x+22+246*(p*3%1), y+145)], TEAL, 6)


def ladder(d, sample, previous, y=911):
    low, high = sample
    gate = not high
    result = calcular(low, high, previous)
    color = lambda enabled: TEAL if enabled else MUTED
    caja(d, (72, y, 1000, y+294), '#0B202B')
    txt(d, (102, y+22), "LADDER  /  Arranque y auto-mantenimiento", 29, TEAL, True)
    cy, by = y+125, y+224
    for x in (139, 928):
        linea(d, [(x, cy-52), (x, by+22)], MUTED, 6)

    def contacto(x, yy, label, signal, cutoff=False):
        txt(d, (x, yy-50), label, 23, WHITE, True, anchor='mm')
        for xx in (x-21, x+21):
            linea(d, [(xx, yy-28), (xx, yy+28)], color(signal), 5)
        if cutoff:
            linea(d, [(x-30, yy+31), (x+30, yy-31)], color(signal), 4)
        if signal:
            linea(d, [(x-21, yy), (x+21, yy)], TEAL, 4)

    linea(d, [(139, cy), (288, cy)], TEAL, 5)
    contacto(309, cy, "Nivel alto", gate, True)
    linea(d, [(330, cy), (434, cy), (434, by), (528, by)], color(gate), 5)
    linea(d, [(434, cy), (528, cy)], color(gate), 5)
    contacto(549, cy, "Nivel bajo", gate and low)
    contacto(549, by, "Válvula previa", gate and previous)
    linea(d, [(570, cy), (670, cy)], color(gate and low), 5)
    linea(d, [(570, by), (670, by), (670, cy)], color(gate and previous), 5)
    for pt in ((434, cy), (670, cy)):
        xx, yy = pt
        d.ellipse((xx-5, yy-5, xx+5, yy+5), fill=color(gate if xx==434 else result))
    linea(d, [(670, cy), (740, cy)], color(result), 5)
    linea(d, [(813, cy), (928, cy)], color(result), 5)
    d.arc((740, cy-34, 813, cy+34), 118, 242, fill=color(result), width=5)
    d.arc((740, cy-34, 813, cy+34), 298, 62, fill=color(result), width=5)
    txt(d, (777, cy-50), "Válvula", 23, WHITE, True, anchor='mm')
    txt(d, (777, cy+57), str(result), 26, color(result), True, anchor='mm')


def code(d, t, y=915):
    caja(d, (72, y, 1000, y+280), '#0B202B')
    txt(d, (106, y+27), "ST  /  Orden memorizada entre niveles", 29, TEAL, True)
    txt(d, (106, y+86), "Valvula := NOT NivelAlto AND", 36, WHITE, True)
    txt(d, (106, y+138), "    (NivelBajo OR Valvula);", 36, WHITE, True)
    if t % 1 < .5:
        linea(d, [(106, y+189), (790, y+189)], TEAL, 3)
    txt(d, (106, y+222), "A la derecha, Válvula es el estado anterior.", 26, MUTED)


def verdad(d, selected, y=913):
    for x, label in ((230, "Nivel del agua"), (550, "Antes"), (830, "Después")):
        txt(d, (x, y+10), label, 31, TEAL, True, anchor='mm')
    for j, (zone, level, previous) in enumerate(CASOS):
        yy = y+49+j*63
        caja(d, (91, yy, 977, yy+52), '#17413F' if j == selected else '#0B202B')
        value = calcular(*sensores(level), previous)
        for x, v in ((230, zone), (550, str(previous)), (830, str(value))):
            txt(d, (x, yy+26), v, 29, WHITE, j==selected, anchor='mm')


def frame(t, *, credito_musica=None, fuente_musica=None, licencia_musica=None):
    t = float(t)
    i = max(0, min(len(CUES)-1, int(t//6)))
    p = max(0., min(.999999, t/6-i))
    physical, sample, value, valve, stage = estado(i, p)
    im = base("EP. 021", "21 / AUTOMATIZACIÓN", *HEAD[i], CUES[i][2])
    d = ImageDraw.Draw(im)
    banco(d, physical, valve, nivel_tanque(i, p), p)
    if i in (5, 6):
        ladder(d, sample, estado_previo(i, p))
    elif i == 8:
        code(d, t)
    elif i == 9:
        ladder(d, sample, estado_previo(i, p), y=869)
        txt(d, (103, 1190), "ST: Valvula := NOT NivelAlto AND", 33, WHITE, True)
        txt(d, (103, 1241), "     (NivelBajo OR Valvula);", 33, WHITE, True)
    elif i == 11:
        verdad(d, min(3, int(p*4)))
    else:
        scan(d, 0 if i == 3 else stage, sample, value, valve, p)
        if i == 7:
            txt(d, (103, 1160), "Nivel alto → nueva copia → cierre de la válvula.", 31, AMBER, True)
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
