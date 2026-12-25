"""Composición determinista v2: tema explícito, definición, visual y aplicación.
La escena original v1 se conserva como fuente del diagrama animado; no se inserta
narración ni se rasterizan títulos como parte de la imagen de origen.
"""
from functools import lru_cache
from io import BytesIO
from pathlib import Path
import os
import re

from PIL import Image, ImageDraw, ImageFont, ImageChops
from matplotlib import rc_context
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import math_to_image

W,H=1080,1920
BG='#071c29'; PANEL='#0b2b3c'; GRID='#285264'
WHITE='#f5f2e9'; MUTED='#b5c7d0'; CYAN='#0ed6c2'; AMBER='#ffc66a'
ROOT=Path(__file__).resolve().parents[2]
FONT=Path(os.environ.get('INTELLECTA_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter'))
LOGO=ROOT/'assets/identidad/Intellecta_Imagen_Perfil.png'

@lru_cache(maxsize=None)
def font(size,bold=False):
    names=('Inter_700Bold.ttf','Inter-Bold.ttf','Inter-Bold.otf') if bold else ('Inter_400Regular.ttf','Inter-Regular.ttf','Inter-Regular.otf')
    path=next((FONT/n for n in names if (FONT/n).is_file()),None)
    if path is None: raise FileNotFoundError('Inter: configurar INTELLECTA_FONT_DIR')
    return ImageFont.truetype(str(path),size)

def lines(text,f,width):
    result=[]
    for part in str(text).split('\n'):
        curr=''
        for word in part.split():
            candidate=(curr+' '+word).strip()
            if f.getlength(candidate)<=width: curr=candidate
            else:
                if curr: result.append(curr)
                if f.getlength(word)>width: raise ValueError(f'Palabra fuera del ancho: {word}')
                curr=word
        if curr: result.append(curr)
    return result

def fit(text,width,height,start,minimum,bold=False,max_lines=3):
    for size in range(start,minimum-1,-1):
        f=font(size,bold)
        try: ll=lines(text,f,width)
        except ValueError: continue
        step=int(size*1.16)
        if len(ll)<=max_lines and (len(ll)*step)<=height:
            return f,ll,step
    raise ValueError(f'Texto no legible sin reducir de {minimum}px: {text}')

def draw_text(d,text,box,start,minimum,bold=False,color=WHITE,max_lines=3,align='left'):
    x,y,x2,y2=box; f,ll,step=fit(text,x2-x,y2-y,start,minimum,bold,max_lines)
    for j,line in enumerate(ll):
        tx=x if align=='left' else (x+x2)//2
        d.text((tx,y+j*step),line,fill=color,font=f,anchor='lt' if align=='left' else 'mt')
    return {'font_px':f.size,'lines':len(ll),'box':list(box)}

@lru_cache(maxsize=1024)
def formula_image(expr):
    if '$' in expr: raise ValueError('Fórmula sin delimitadores $')
    stream=BytesIO()
    with rc_context({'savefig.transparent':True, 'savefig.facecolor':'none'}):
        math_to_image('$'+expr+'$',stream,prop=FontProperties(size=39),dpi=120,color=WHITE,format='png')
    stream.seek(0); im=Image.open(stream).convert('RGBA')
    # La validez de contraste se comprueba también por el canal alfa.
    if im.getchannel('A').getextrema()[0] != 0: raise ValueError('Fondo de fórmula no transparente')
    bbox=im.getbbox()
    if bbox is None: raise ValueError('Fórmula vacía')
    return im.crop(bbox)

def place_formula(im,expr,box):
    x,y,x2,y2=box; q=formula_image(expr)
    scale=min((x2-x)/q.width,(y2-y)/q.height,1.0)
    dims=(max(1,round(q.width*scale)),max(1,round(q.height*scale)))
    if scale<.54: raise ValueError(f'Fórmula demasiado densa ({scale:.2f}): {expr}')
    if dims!=q.size:q=q.resize(dims,Image.Resampling.LANCZOS)
    im.paste(q,((x+x2-q.width)//2,(y+y2-q.height)//2),q)
    return {'scale':round(scale,3),'size':list(q.size)}

def compose(original,topic,scene,i,total,ep,u=1,return_report=False):
    if original.size!=(W,H):raise ValueError('Escena original con tamaño inesperado')
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    # Marca compacta, tema permanente y título del paso con mayor jerarquía.
    logo=Image.open(LOGO).convert('RGB').resize((68,68),Image.Resampling.LANCZOS)
    im.paste(logo,(64,72));d.text((146,83),'INTELLECTA',font=font(29,True),fill=WHITE)
    d.text((955,94),f'{ep} · {i:02}/{total:02}',font=font(27,True),fill=CYAN,anchor='rt')
    d.line((64,150,960,150),fill=GRID,width=3)
    report={'topic':draw_text(d,topic.upper(),(70,172,952,257),42,32,True,CYAN,2)}
    report['title']=draw_text(d,scene['title'],(70,260,952,382),57,44,True,WHITE,2)
    # Definición esencial: máximo dos líneas, medida en píxeles.
    report['definition']=draw_text(d,scene['definition'],(70,383,952,478),35,30,False,MUTED,2)
    # Recortar exclusivamente el panel gráfico; se conserva la relación de aspecto.
    # El marcador animado y contenido hasta y=1495 pertenecen a la imagen original.
    crop=original.crop((55,465,970,1495))
    target=(67,489,953,1370)
    scale=min((target[2]-target[0])/crop.width,(target[3]-target[1])/crop.height)
    size=(round(crop.width*scale),round(crop.height*scale))
    crop=crop.resize(size,Image.Resampling.LANCZOS)
    pos=((target[0]+target[2]-size[0])//2,(target[1]+target[3]-size[1])//2)
    im.paste(crop,pos)
    report['visual']={'source_box':[55,465,970,1495],'destination_box':[pos[0],pos[1],pos[0]+size[0],pos[1]+size[1]],'scale':round(scale,3)}
    # Franja de estudio, no de narración: fórmula o principio + aplicación concreta.
    d.rounded_rectangle((65,1380,958,1720),radius=22,fill=PANEL,outline=GRID,width=3)
    expr=scene.get('formula','').strip()
    if expr:
        d.text((90,1400),'EXPRESIÓN CLAVE',font=font(27,True),fill=CYAN,anchor='lt')
        report['formula']=place_formula(im,expr,(85,1440,938,1555))
        d.line((90,1563,933,1563),fill=GRID,width=2)
        d.text((90,1580),'APLICACIÓN / INTERPRETACIÓN',font=font(26,True),fill=AMBER,anchor='lt')
        report['application']=draw_text(d,scene['application'],(90,1620,934,1708),35,29,False,WHITE,2)
    else:
        d.text((90,1410),'APLICACIÓN / INTERPRETACIÓN',font=font(28,True),fill=AMBER,anchor='lt')
        report['application']=draw_text(d,scene['application'],(90,1470,934,1698),43,34,False,WHITE,4)
    d.text((510,1760),'CONOCIMIENTO EN MOVIMIENTO',font=font(23,True),fill=MUTED,anchor='mt')
    d.rounded_rectangle((70,1802,950,1810),radius=4,fill=GRID)
    d.rounded_rectangle((70,1802,70+int(880*(i-1+float(u))/total),1810),radius=4,fill=CYAN)
    return (im,report) if return_report else im


# Medición en coordenadas originales: evita que la decoración de progreso
# se interprete como movimiento del fenómeno. No modifica ningún fotograma.
SOURCE_VISUAL_BOX = (55, 465, 970, 1495)
LEGACY_PROGRESS_DOT = frozenset({"EP009", "EP039", "EP040", "EP042", "EP046"})

def content_pixel_change(before, after, episode):
    """Detecta cambios de píxeles en el panel, no calidad didáctica.

    El punto decorativo de los cinco renderers históricos está en y=1460–1476.
    Se excluye en la imagen original, antes del remuestreo; no se enmascara
    ningún gráfico de los demás episodios. La revisión semántica sigue siendo
    obligatoria (un cambio de píxeles no demuestra una explicación animada).
    """
    if before.size != (W, H) or after.size != (W, H):
        raise ValueError("Tamaño inesperado de imagen original")
    left, top, right, bottom = SOURCE_VISUAL_BOX
    delta = ImageChops.difference(before.convert("RGB"), after.convert("RGB"))
    if episode in LEGACY_PROGRESS_DOT:
        delta.paste((0, 0, 0), (left, 1460, right, 1477))
    return delta.crop((left, top, right, bottom)).getbbox() is not None


def scene_content_pixel_change(source_frame, i, episode):
    final = source_frame(i, 1)
    return any(content_pixel_change(final, source_frame(i, u), episode)
               for u in (.4, .75))
