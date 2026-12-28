"""Renderer original determinista para fotogramas de revisión. No produce medios finales."""
import os, sys, math, json, hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[3]
os.environ.setdefault('INTELLECTA_FONT_DIR',str(ROOT/'build/fuentes'))
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER,draw_text
from cheatsheets import style as cs

def text(d,x,y,s,size=38,color=WHITE,bold=False,anchor='mt'):
    d.text((x,y),s,font=font(size,bold),fill=color,anchor=anchor)
def arrow(d,x,y,x2,y2,col=CYAN):
    d.line((x,y,x2,y2),fill=col,width=5)
    a=math.atan2(y2-y,x2-x)
    d.polygon([(x2,y2),(x2-20*math.cos(a-.55),y2-20*math.sin(a-.55)),(x2-20*math.cos(a+.55),y2-20*math.sin(a+.55))],fill=col)

def art(data,u=1):
    kind,payload=data
    im=Image.new('RGB',(1080,1920),BG); d=ImageDraw.Draw(im)
    if kind=='flow':
        n=len(payload); step=min(245,880//n)
        for i,(a,b) in enumerate(payload):
            y=510+i*step; h=step-37
            d.rounded_rectangle((105,y,920,y+h),22,fill=PANEL,outline=AMBER if u<1 and i==min(n-1,int(u*n)) else CYAN if i==n-1 else GRID,width=3)
            draw_text(d,a,(135,y+17,895,y+65),40,30,True,CYAN if i==n-1 else AMBER,max_lines=1,align='center')
            draw_text(d,b,(140,y+67,890,y+h-8),34,26,False,WHITE,max_lines=3,align='center')
            if i<n-1:arrow(d,512,y+h+3,512,y+step-4)
    elif kind=='bars':
        title, items, note=payload
        draw_text(d,title,(95,520,930,618),42,31,True,CYAN,2,align='center')
        for i,(label,value,col) in enumerate(items):
            y=650+i*205
            text(d,125,y,label,37,WHITE,True,'lt')
            d.rounded_rectangle((125,y+60,905,y+135),14,fill=GRID)
            width=int(780*value)
            if width:d.rounded_rectangle((125,y+60,125+width,y+135),12,fill=CYAN if col else AMBER)
            text(d,885,y+143,f'{value:.3f}',35,WHITE,True,'rt')
            if u<1 and i==min(len(items)-1,int(u*len(items))):d.rounded_rectangle((117,y+53,913,y+142),16,outline=WHITE,width=3)
        draw_text(d,note,(110,1320,925,1460),33,27,False,MUTED,3,align='center')
    elif kind=='timeline':
        left,right,items=payload
        text(d,230,525,left,37,CYAN,True);text(d,795,525,right,37,AMBER,True)
        d.line((230,585,230,1450),fill=GRID,width=4);d.line((795,585,795,1450),fill=GRID,width=4)
        step=min(170,805//len(items))
        for i,(direction,label,secure) in enumerate(items):
            y=625+i*step; a,b=(230,795) if direction=='>' else (795,230)
            draw_text(d,label,(250,y-10,775,y+80),33,27,False,WHITE,2,align='center')
            arrow(d,a,y+77,b,y+77,CYAN if secure else AMBER)
            if u<1 and i==min(len(items)-1,int(u*len(items))):
                xx=a+(b-a)*((u*len(items))%1);d.ellipse((xx-10,y+67,xx+10,y+87),fill=WHITE)
            text(d,b,y+105,'cifrado' if secure else 'visible',26,MUTED)
    elif kind=='code':
        title,lines,result=payload
        text(d,510,525,title,38,CYAN,True)
        d.rounded_rectangle((95,595,925,1210),20,fill=PANEL,outline=GRID,width=3)
        f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',30)
        for i,l in enumerate(lines):
            assert f.getlength(l)<790,l
            if u<1 and i==min(len(lines)-1,int(u*len(lines))):d.rounded_rectangle((105,619+i*49,915,661+i*49),8,fill='#173f4a')
            d.text((115,625+i*49),l,font=f,fill=WHITE)
        draw_text(d,result,(110,1245,915,1450),36,28,True,AMBER,4,align='center')
    else:raise ValueError(kind)
    return im

def make_card(cid,index,total,title,subtitle,items,footer,cat):
    im,d=cs.page(cid,title,subtitle,index,total,cat)
    for j,(a,b,c) in enumerate(items):
        y=260+j*260; cs.box(d,(60,y,1020,y+235),a)
        if b: place_formula(im,b,(90,y+62,990,y+134)); ypos=y+145
        else:ypos=y+82
        assert cs.wrapped(d,(90,ypos),c,900,26,cs.MUTED)<y+238,(cid,index,j)
    assert cs.wrapped(d,(77,1070),footer,935,30,cs.TEAL,True)<1260
    return im
