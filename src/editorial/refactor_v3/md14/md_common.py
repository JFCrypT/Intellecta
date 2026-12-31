from common import *
class MD(Base):
 section='MATEMÁTICA DISCRETA'
def tag(s,y=3.96):return line(s,y,33,A)
def footer(s,y=-5.55,col=M):return line(s,y,27,col)
def stemplot(s,vals,yl,marks=None,first=0,cy=.5,cols=None,run=.26):
 n=len(vals);x0=first
 g,p=graph((x0,x0+n-1),yl,cy=cy,w=6.6,h=4.7,xt=list(range(x0,x0+n)),yt=marks,xlabel='n',ylabel='aₙ')
 s.play(FadeIn(g),run_time=.4)
 nodes=VGroup()
 for i,v in enumerate(vals):
  k=i+x0;c=C if cols is None else cols[i];stem=Line(p(k,0 if yl[0]<=0<=yl[1] else yl[0]),p(k,v),color=c,stroke_width=4)
  dot=Dot(p(k,v),radius=.08,color=c)
  labelv=Lb(f'{v:g}',p(k,v)[0],p(k,v)[1]+.31,26,c,maxw=1.4)
  s.play(Create(stem),FadeIn(dot),FadeIn(labelv),run_time=run);nodes.add(stem,dot,labelv)
 return g,p
def flow(s,items,ys=(2.9,1.5,.1,-1.3),col=C):
 prev=None
 for item,y in zip(items,ys):
  m=box(item[0],item[1],0,y,w=7.6,col=col)
  if prev is not None:s.play(GrowArrow(Arrow([0,prev-.65,0],[0,y+.65,0],buff=.02,color=M,stroke_width=2)),run_time=.20)
  s.play(FadeIn(m,shift=UP*.15),run_time=.34);prev=y
