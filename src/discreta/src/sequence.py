from src.style import *
from src.arith import steps

def discrete(s, vals, ymin=None, ymax=None, note='', c=CYAN, first_index=0):
    vals=list(map(float,vals));n=len(vals)
    ymin=min(0,min(vals)) if ymin is None else ymin
    ymax=max(0,max(vals)) if ymax is None else ymax
    if ymax==ymin:ymax=ymin+1
    xs=np.linspace(-3.2,3.2,n);p=lambda v:-2.1+4.45*(v-ymin)/(ymax-ymin)
    y0=p(0)
    s.add(Line([-3.45,y0,0],[3.45,y0,0],stroke_color=EDGE),Line([-3.45,-2.1,0],[-3.45,2.55,0],color=EDGE), label('aₙ',-3.45,2.9,24,CYAN),label('n',3.5,-2.9,24,CYAN))
    for v in [ymin,0,ymax]:
        if ymin<=v<=ymax:s.add(label(f'{v:g}',-3.7,p(v),20,MUTED,.6))
    for i,(x,v)in enumerate(zip(xs,vals)):
        u=Dot([x,p(v),0],color=c,radius=.105);stem=Line([x,y0,0],[x,p(v),0],stroke_width=4,color=c)
        z=label(f'{v:.4g}',x,p(v)+(.30 if v>=0 else -.30),21,c,.69)
        s.add(label(i+first_index,x,-2.62,20,MUTED,.65));s.play(Create(stem),FadeIn(u),FadeIn(z),run_time=.27)
    if note:s.play(FadeIn(label(note,0,-3.35,25,AMBER)),run_time=.3)
    s.wait(.35)

def complex_mode(s):
    # Real and imaginary parts of a true complex sequence; index n is third axis.
    theta=ValueTracker(.55); growth=ValueTracker(0);nmax=8
    z=[(-1-2j)*(1j/2)**n for n in range(nmax)]
    def p(n,r,i):
        a=theta.get_value(); X=2.65*(n/7-.5)*2;Y=1.1*r;Z=1.1*i
        return np.array([X*np.cos(a)-Y*np.sin(a), .37*(X*np.sin(a)+Y*np.cos(a))+.77*Z,0])
    def draw():
        g=VGroup()
        for end,name in (([7,0,0],'n'),([0,2.2,0],'Re'),([0,0,2.4],'Im')):
            q=p(*end);g.add(Line(p(0,0,0),q,color=EDGE,stroke_width=2),label(name,q[0]+.16,q[1]+.14,20,MUTED))
        for n,v in enumerate(z):
            if n>growth.get_value()+.01:break
            q=p(n,v.real,v.imag);base=p(n,0,0);g.add(Line(base,q,color=GRID,stroke_width=2),Dot(q,color=AMBER if n==0 else CYAN,radius=.09))
            if n<3:g.add(label(f'n={n}',q[0],q[1]+.25,20,WHITE))
            if n>0:g.add(DashedLine(p(n-1,z[n-1].real,z[n-1].imag),q,color=CYAN,stroke_width=2,dash_length=.08))
        return g
    g=always_redraw(draw);s.add(g);s.play(growth.animate.set_value(7),theta.animate.set_value(1.15),run_time=3.8,rate_func=linear)
    s.play(theta.animate.set_value(-.10),run_time=1.25);s.add(label('aₙ = Re(zₙ) · puntos discretos',0,-3.05,27,AMBER));s.wait(.4)
