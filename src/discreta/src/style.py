from manim import *
import numpy as np
BG='#071c29'; CYAN='#0ed6c2'; AMBER='#ffc66a'; WHITE='#f5f2e9'; MUTED='#b5c7d0'; GRID='#285264'; EDGE='#54889b'; ROSE='#f47f92'; CARD='#0d2938'
config.frame_width=9
config.frame_height=16
config.pixel_width=720
config.pixel_height=1280
config.frame_rate=12
config.background_color=BG
def txt(s,size=30,color=WHITE,w=7.8):
    o=Text(str(s),font='Inter',font_size=size,color=color)
    if o.width>w:o.scale_to_fit_width(w)
    return o
def label(s,x=0,y=0,size=30,c=WHITE,w=7.8):return txt(s,size,c,w).move_to([x,y,0])
def block(s,x,y,size=27,c=WHITE,w=7.6):
    lines=str(s).split('\n')
    g=VGroup(*[txt(l,size,c,w) for l in lines]).arrange(DOWN,buff=.10,aligned_edge=LEFT)
    return g.move_to([x,y,0])
def header(ep,i,n,topic,title,sub,formula,take):
    logo=VGroup(Line([-3.69,7.24,0],[-3.69,6.98,0],color=CYAN,stroke_width=5),Line([-3.69,6.98,0],[-3.49,6.98,0],color=CYAN,stroke_width=5),Line([-3.55,7.12,0],[-3.55,6.88,0],color=WHITE,stroke_width=5),Line([-3.55,6.88,0],[-3.35,6.88,0],color=WHITE,stroke_width=5),label('INTELLECTA',-2.05,7.10,27,WHITE,2.35))
    bar=Line([-3.94,6.75,0],[3.94,6.75,0],color=GRID,stroke_width=2)
    info=label(f'{ep} · {i:02}/{n:02}',2.9,7.08,23,CYAN,2.25)
    topicT=label(topic.upper(),0,6.25,26,CYAN,7.8)
    titleT=label(title,0,5.65,40,WHITE,7.8)
    subT=block(sub,0,4.82,27,MUTED,7.6)
    rec=RoundedRectangle(width=7.85,height=2.78,corner_radius=.2,stroke_color=GRID,stroke_width=2,fill_color=CARD,fill_opacity=1).move_to([0,-5.50,0])
    a=label('EXPRESIÓN CLAVE',-2.44,-4.55,23,CYAN,2.8);b=label(formula,0,-5.02,36,WHITE,7.3)
    divider=Line([-3.7,-5.57,0],[3.7,-5.57,0],color=GRID,stroke_width=1.2)
    d=label('INTERPRETACIÓN',-2.55,-5.80,22,AMBER,2.6);e=block(take,0,-6.43,24,WHITE,7.3)
    footer=label('CONOCIMIENTO EN MOVIMIENTO',0,-7.25,20,MUTED,7.1)
    progress=Line([-3.85,-7.55,0],[3.85,-7.55,0],stroke_width=5,color=GRID);fill=Line([-3.85,-7.55,0],[-3.85+7.7*i/n,-7.55,0],stroke_width=5,color=CYAN)
    return VGroup(logo,bar,info,topicT,titleT,subT,rec,a,b,divider,d,e,footer,progress,fill)

def pill(s,x,y,w=3.1,h=.65,c=CYAN,size=26):
    r=RoundedRectangle(width=w,height=h,corner_radius=.13,stroke_width=2,stroke_color=c,fill_color=CARD,fill_opacity=1).move_to([x,y,0])
    return VGroup(r,label(s,x,y,size,c,w-.26))
def grid_labels(data,center=(0,0),cell_w=1.05,cell_h=.63,highlight=None):
    highlight=highlight or set();n=len(data);m=len(data[0]);g=VGroup()
    for i,row in enumerate(data):
        for j,v in enumerate(row):
            x=center[0]+(j-(m-1)/2)*cell_w;y=center[1]+((n-1)/2-i)*cell_h
            c=AMBER if (i,j) in highlight else (CYAN if i==0 or j==0 else GRID)
            r=RoundedRectangle(width=cell_w-.04,height=cell_h-.04,corner_radius=.10,stroke_width=1.8,stroke_color=c,fill_color=CARD,fill_opacity=1).move_to([x,y,0])
            g.add(VGroup(r,label(v,x,y,27,AMBER if (i,j) in highlight else (CYAN if i==0 or j==0 else WHITE),cell_w-.18)))
    return g
