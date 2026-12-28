"""Reproducible Intellecta photograms. No final media."""
import sys, os, json, hashlib, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
OUT=Path(__file__).resolve().parent
ROOT=Path(os.environ.get("INTELLECTA_REPO",str(OUT.parents[1]/"repo")))
os.environ.setdefault("INTELLECTA_FONT_DIR",str(ROOT/"build/fuentes"))
os.environ.setdefault("MPLCONFIGDIR",str(ROOT/"build/cache"))
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER,draw_text,content_pixel_change
from cheatsheets import style as cs
def text(d,x,y,s,n=33,c=WHITE,b=False,a='mt'):
    f=font(n,b)
    assert f.getlength(str(s))<870, (s,n)
    d.text((x,y),str(s),font=f,fill=c,anchor=a)
def box(d,r,col=GRID):
    d.rounded_rectangle(r,20,fill=PANEL,outline=col,width=3)
def arrow(d,p,q,col=CYAN):
    a=math.atan2(q[1]-p[1],q[0]-p[0]);d.line([p,q],fill=col,width=5);d.polygon([q,(q[0]-17*math.cos(a-.52),q[1]-17*math.sin(a-.52)),(q[0]-17*math.cos(a+.52),q[1]-17*math.sin(a+.52))],fill=col)
def cards(d,items,u=1):
    h=160; gap=40
    y=540 if len(items)>=4 else 570
    for i,(title,sub) in enumerate(items):
        color=AMBER if i==min(len(items)-1,int(u*len(items))) else GRID
        box(d,(112,y,913,y+h),color)
        draw_text(d,title,(140,y+18,880,y+75),38,30,True,CYAN,1,'center')
        draw_text(d,sub,(140,y+78,880,y+h-8),31,25,False,WHITE,2,'center')
        if i<len(items)-1: arrow(d,(512,y+h),(512,y+h+gap-6))
        y+=h+gap
def rows(d,header,data,u=1,selected=None):
    x=90;y=560;w=850; n=len(header);cw=w/n
    box(d,(x,y,x+w,y+110),CYAN)
    for j,v in enumerate(header):text(d,int(x+cw*(j+.5)),y+32,v,29,CYAN,True)
    for i,rr in enumerate(data):
        y+=120
        color=AMBER if i==(min(len(data)-1,int(u*len(data))) if selected is None or u<.99 else selected) else GRID
        box(d,(x,y,x+w,y+110),color)
        for j,v in enumerate(rr):
            f=font(33,True)
            size=33
            while f.getlength(str(v))>cw-14 and size>23:size-=1;f=font(size,True)
            assert f.getlength(str(v))<=cw-12,(v,cw)
            d.text((int(x+cw*(j+.5)),y+55),str(v),font=f,fill=WHITE,anchor="mm")
def bars(d,vals,unit,footer,u=1):
    maxv=max(v[1] for v in vals);y=575
    for i,(label,v) in enumerate(vals):
        text(d,105,y,label,34,CYAN if i%2==0 else AMBER,True,'lt')
        box(d,(105,y+60,905,y+130))
        width=max(1,int(794*v/maxv*min(1,.15+u*.85)))
        d.rounded_rectangle((108,y+63,108+width,y+127),13,fill=CYAN if i%2==0 else AMBER)
        text(d,105,y+145,f"{v:g} {unit}".strip(),36,WHITE,True,'lt')
        y+=222
    draw_text(d,footer,(100,1270,910,1420),32,25,False,MUTED,3,'center')
def probability_bars(d,vals,unit,footer,u=1):
    y=575
    text(d,105,535,"0%",27,MUTED,False,"lt")
    text(d,905,535,"100%",27,MUTED,False,"rt")
    for i,(label,v) in enumerate(vals):
        text(d,105,y,label,34,CYAN if i%2==0 else AMBER,True,"lt")
        box(d,(105,y+60,905,y+130))
        width=int(794*v/100*min(1,.15+u*.85))
        if width>0:d.rounded_rectangle((108,y+63,108+width,y+127),min(13,width//2),fill=CYAN if i%2==0 else AMBER)
        text(d,105,y+145,f"{v:g} {unit}".strip().replace(".",","),36,WHITE,True,"lt")
        y+=222
    draw_text(d,footer,(100,1270,910,1420),32,25,False,MUTED,3,"center")
def loop(d,items,u=1):
    # arrows of process + feedback + exit decision (with safe boundaries)
    y=510; h=145; gap=44
    for i,(title,sub) in enumerate(items):
        color=AMBER if i==min(len(items)-1,int(u*len(items))) else GRID
        box(d,(185,y,830,y+h),color)
        draw_text(d,title,(205,y+12,810,y+64),36,29,True,CYAN,1,"center")
        draw_text(d,sub,(205,y+65,810,y+h-6),29,25,False,WHITE,2,"center")
        if i<len(items)-1:arrow(d,(507,y+h),(507,y+h+gap-5))
        y+=h+gap
    last_y=510+3*(h+gap)+h//2
    d.line([(185,last_y),(112,last_y),(112,580)],fill=CYAN,width=5)
    arrow(d,(112,580),(180,580))
    d.rounded_rectangle((64,948,170,990),8,fill=BG)
    text(d,117,956,"seguir",25,CYAN,True)
    # exit, below update
    arrow(d,(507,510+3*(h+gap)+h),(507,1310),AMBER)
    box(d,(300,1321,710,1428),AMBER)
    text(d,505,1345,"CIERRE",31,AMBER,True)
    text(d,505,1388,"Criterio cumplido",25,WHITE)
def code(d,ls,title,result,u=1):
    y=535; sz=25 if len(ls)>12 else 30; step=36 if len(ls)>12 else 44
    box(d,(95,y,930,y+86+len(ls)*step),CYAN)
    text(d,125,y+20,title,30,CYAN,True,'lt')
    ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',sz)
    for i,l in enumerate(ls):
        assert ff.getlength(l)<795, (l,ff.getlength(l))
        if i==min(len(ls)-1,int(u*len(ls))): d.rounded_rectangle((110,y+70+i*step,914,y+70+(i+1)*step),9,fill="#173f4a")
        d.text((125,y+75+i*step),l,font=ff,fill=WHITE)
    draw_text(d,result,(110,y+110+len(ls)*step,920,1460),36,27,True,AMBER,4,'center')
def matrix(d,labels,mat,u=1):
    # matrix table with compact rows and visible causal masks / numerical weights
    rows(d,labels,mat,u)
def art(spec,u=1):
    im=Image.new("RGB",(1080,1920),BG);d=ImageDraw.Draw(im)
    kind=spec[0]
    if kind=="cards": cards(d,spec[1],u)
    elif kind=="table":
        rows(d,spec[1],spec[2],u)
        if len(spec)>3: draw_text(d,spec[3],(105,1225,915,1450),33,26,True,AMBER,4,'center')
    elif kind=="bars": bars(d,spec[1],spec[2],spec[3],u)
    elif kind=="probability": probability_bars(d,spec[1],spec[2],spec[3],u)
    elif kind=="selected_table":
        rows(d,spec[1],spec[2],u,spec[4]);draw_text(d,spec[3],(105,1225,915,1450),33,26,True,AMBER,4,"center")
    elif kind=="loop":loop(d,spec[1],u)
    elif kind=="code": code(d,spec[1],spec[2],spec[3],u)
    elif kind=="matrix": matrix(d,spec[1],spec[2],u)
    else:raise ValueError(kind)
    return im
def save_revision(im,ident,i):
    oldname=f"{ident}_v1.0_{i:02}.png"
    orig=OUT.parents[1]/"prioritarios"/OUT.name/oldname
    before=hashlib.sha256(orig.read_bytes()).hexdigest()
    tmp=OUT/f"{ident}_v1.1_{i:02}.png"
    im.save(tmp,optimize=True)
    after=hashlib.sha256(tmp.read_bytes()).hexdigest()
    changed=before!=after
    oldcopy=OUT/oldname
    if changed:
        if oldcopy.exists():oldcopy.unlink()
        dest=tmp
    else:
        import shutil
        tmp.unlink();shutil.copy2(orig,oldcopy);dest=oldcopy
    audit=json.loads((OUT.parents[1]/"auditoria_prioritarios/ciclos01_03.json").read_text())
    match=next(a for a in audit if a["id"]==ident and int(a["indice"])==i)
    if match["dictamen"]!="PASS": assert changed,(ident,i,match["dictamen"])
    else: assert not changed,(ident,i,"unexpected changed PASS")
    return dest,dict(original_file=oldname,original_sha256=before,new_sha256=after,changed=changed,
                     audit_status=match["dictamen"],audit_resolution=match["correccion"] if changed else "Sin cambio necesario; PNG conservado byte a byte.")
def render(data, sheets, section, checks):
    qa=checks();records=[]
    for ep,(topic,ss) in data.items():
        report=[]
        storyboard=[]
        for i,scene in enumerate(ss,1):
            title,definition,formula,application,visual,voice=scene
            sheet=dict(title=title,definition=definition,formula=formula or "",application=application)
            im,meta=compose(art(visual),topic,sheet,i,len(ss),ep,1,return_report=True)
            assert content_pixel_change(art(visual,.35),art(visual,1),ep),(ep,i)
            p,change=save_revision(im,ep,i)
            assert Image.open(p).size==(1080,1920)
            records.append(dict(id=ep,scene=i,title=title,file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,dimensions=[1080,1920],**change))
            storyboard.append(dict(scene=i,**sheet,voiceover=voice,visual=visual))
            report.append(meta)
        (OUT/f"{ep}_storyboard.json").write_text(json.dumps(dict(episode=ep,title=topic,version="v1.1",status="PENDING_VISUAL_APPROVAL_V1_1",target_seconds=85,scenes=storyboard),ensure_ascii=False,indent=2)+"\n")
        (OUT/f"{ep}_guion.md").write_text("# "+topic+"\n\n"+"\n\n".join(f"## Escena {i}: {row[0]}\n\n{row[-1]}" for i,row in enumerate(ss,1))+"\n")
        (OUT/f"{ep}_visual_report.json").write_text(json.dumps(report,indent=2)+"\n")
    for sid,(category,pages) in sheets.items():
        for i,(title,sub,content,footer) in enumerate(pages,1):
            im,d=cs.page(sid,title,sub,i,len(pages),category)
            for j,(heading,expr,body) in enumerate(content):
                y=258+j*260;cs.box(d,(60,y,1020,y+240),heading)
                if expr:
                    place_formula(im,expr,(85,y+64,995,y+136))
                    assert cs.wrapped(d,(90,y+151),body,900,27,cs.MUTED)<y+239,(sid,i,j,body)
                else:
                    assert cs.wrapped(d,(90,y+77),body,900,31,cs.FG)<y+239,(sid,i,j,body)
            assert cs.wrapped(d,(77,1066),footer,937,31,cs.TEAL,True)<1260
            p,change=save_revision(im,sid,i)
            assert Image.open(p).size==(1080,1350)
            records.append(dict(id=sid,scene=i,title=title,file=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,dimensions=[1080,1350],**change))
        (OUT/f"{sid}_storyboard.json").write_text(json.dumps(dict(id=sid,category=category,version="v1.1",status="PENDING_VISUAL_APPROVAL_V1_1",pages=pages),ensure_ascii=False,indent=2)+"\n")
    (OUT/"MANIFEST_FOTOGRAMAS.json").write_text(json.dumps(dict(cycle=section,version="v1.1",status="PENDING_VISUAL_APPROVAL_V1_1",records=records),ensure_ascii=False,indent=2)+"\n")
    (OUT/"QA_PRE_APROBACION.json").write_text(json.dumps(dict(status="PASS_PRE_APPROVAL_REVISION_V1_1",checks=qa,frames=len(records),source="FUENTES.md",limits="Aprobación visual y auditoría posterior pendientes; no producción final."),ensure_ascii=False,indent=2)+"\n")
    print(len(records),"PNG renders verified.")
