"""Helpers gráficos originales para las láminas CS003–CS005."""
import io
from PIL import Image
from matplotlib.mathtext import math_to_image
from matplotlib import rc_context
from matplotlib.font_manager import FontProperties
from style import *
def eq(im, xy, latex, size=31, color=FG, anchor="lt"):
    fp=FontProperties(size=size*0.72,math_fontfamily="dejavusans")
    output=io.BytesIO()
    with rc_context({"savefig.transparent": True}):
        math_to_image("$"+latex+"$",output,prop=fp,dpi=100,color=color,format="png")
    output.seek(0)
    q=Image.open(output).convert("RGBA")
    assert q.getchannel("A").getextrema()[0] == 0, "Fórmula sin transparencia"
    x,y=xy
    if anchor[0]=="m": x-=q.width//2
    elif anchor[0]=="r": x-=q.width
    if anchor[1]=="m": y-=q.height//2
    elif anchor[1]=="b": y-=q.height
    im.paste(q,(int(x),int(y)),q)
    return q.size

def section(im,d,rect,title,body=None,accent=TEAL):
    box(d,rect,title,accent)
    if body:
        y=wrapped(d,(rect[0]+25,rect[1]+65),body,rect[2]-rect[0]-50,30,FG)
        assert y<=rect[3]-10,(title,y,rect)

def table(im,d,rows,head,rect=(60,268,1020,1120),colwidth=(340,360,260),fontsz=32,rowh=85):
    x0,y0,x1,y1=rect
    box(d,rect)
    xx=[x0+int(colwidth[0]/2),x0+colwidth[0]+int(colwidth[1]/2),x0+colwidth[0]+colwidth[1]+int(colwidth[2]/2)]
    for x,h in zip(xx,head):text(d,(x,y0+24),h,25,TEAL,True,"mt")
    line(d,(x0+20,y0+66),(x1-20,y0+66),BORDER,2)
    for k,row in enumerate(rows):
        y=y0+66+k*rowh
        assert y+rowh<=y1,(k,y,rowh,y1)
        if k%2: d.rounded_rectangle((x0+10,y+3,x1-10,y+rowh-3),radius=10,fill="#123542")
        for x,c in zip(xx,row):
            if c.startswith("$"): eq(im,(x,y+rowh/2),c[1:],fontsz,FG,"mm")
            else: text(d,(x,y+rowh//2),c,24,MUTED,False,"mm")
    return y0+66+len(rows)*rowh
def block(d,x,y,w,label,h=70):
    d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),radius=10,fill="#194150",outline=BLUE,width=2)
    text(d,(x,y),label,29,FG,True,"mm")
def junction(d,x,y,sign=None,r=20):
    d.ellipse((x-r,y-r,x+r,y+r),fill=PANEL,outline=TEAL,width=3)
    text(d,(x,y),"Σ",24,FG,False,"mm")
    if sign:text(d,(x-30,y+29),sign,23,GOLD,True,"mm")
def pick(d,x,y):d.ellipse((x-6,y-6,x+6,y+6),fill=TEAL)
def poly(d,points,color=TEAL,width=3,tip=True):
    for a,b in zip(points[:-2],points[1:-1]):line(d,a,b,color,width)
    if tip:arrow(d,points[-2],points[-1],color,width,12)
    else:line(d,points[-2],points[-1],color,width)
def note(d,y,content,color=MUTED,size=26,maxw=940):
    ny=wrapped(d,(68,y),content,maxw,size,color,spacing=5)
    assert ny<=1265,ny
