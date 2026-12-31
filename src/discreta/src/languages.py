from src.style import *
from src.arith import steps
from itertools import product
def word(s,w,y=0,c=CYAN,wmax=6.7):
    if not w:return VGroup(pill('ε',0,y,w=1.0,h=.75,c=c,size=34))
    step=min(.94,wmax/len(w));xs=[(i-(len(w)-1)/2)*step for i in range(len(w))]
    return VGroup(*[pill(v,x,y,w=step*.90,h=.74,c=c,size=30)for x,v in zip(xs,w)])
def concat(s,a='ab',b='baa'):
    ga=word(s,a,1.8);gb=word(s,b,.35,AMBER);s.play(FadeIn(ga),FadeIn(gb),run_time=.6)
    result=word(s,a+b,-1.45);g=VGroup(*[z.copy()for z in [*ga,*gb]])
    s.add(g);s.play(*[z.animate.move_to(result[i].get_center())for i,z in enumerate(g)],run_time=1.2)
    s.add(label(f'|{a+b}|={len(a)}+{len(b)}={len(a+b)}',0,-3.05,30,AMBER));s.wait(.4)
def tree(s,k=3):
    points={'' : np.array([0,2.9,0])};s.add(label('ε',0,3.18,23,AMBER),Dot(points[''],color=AMBER,radius=.07))
    for j in range(1,k+1):
        ws=[''.join(a)for a in product('ab',repeat=j)];y=2.9-j*1.66;xs=np.linspace(-3.3,3.3,len(ws))
        lines=VGroup();node=VGroup()
        for x,w in zip(xs,ws):
            p=np.array([x,y,0]);points[w]=p;lines.add(Line(points[w[:-1]],p,color=EDGE,stroke_width=2));node.add(Dot(p,color=CYAN,radius=.085),label(w,x,y-.24,22,CYAN,.75))
        s.play(Create(lines),FadeIn(node),run_time=.7)
    s.add(label('2³=8 cadenas de longitud 3',0,-3.25,26,AMBER));s.wait(.4)
def tokens(s,tests,matcher):
    for j,w in enumerate(tests):
        y=2.5-j*1.05;g=word(s,w,y,CYAN,4.5).shift(LEFT*.65)
        s.play(FadeIn(g),run_time=.24);s.play(FadeIn(label('ACEPTA'if matcher(w)else'RECHAZA',3.0,y,23,AMBER if matcher(w)else ROSE,1.8)),run_time=.22)
    s.wait(.4)
def power(s):
    for i,w in enumerate(['','ab','abab','ababab']):
        y=2.5-i*1.45;g=word(s,w,y,CYAN);s.play(FadeIn(g),run_time=.4)
        s.add(label(f'k={i}',-3.6,y,22,MUTED,.75))
    s.add(label('k puede ser cualquier entero ≥0',0,-3.35,24,AMBER));s.wait(.4)
def pump(s,p=4,j=2,k=1):
    # x=a^j; y=a^k, z=a^(p-j-k)b^p. Example only; proof quantifies all.
    assert 0<k and j+k<=p
    w='a'*p+'b'*p;g=word(s,w,1.6);s.add(g)
    r=SurroundingRectangle(VGroup(*g[j:j+k]),color=AMBER,buff=.05);s.play(Create(r),FadeIn(label('y dentro de los primeros p símbolos',0,2.7,25,AMBER)),run_time=.55)
    s.play(FadeOut(VGroup(*g[j:j+k]),shift=UP*.35),FadeOut(r),run_time=.6)
    z='a'*(p-k)+'b'*p;res=word(s,z,-.65);s.play(FadeIn(res),run_time=.65)
    s.add(label(f'{p-k} letras a, {p} letras b',0,-1.65,29,ROSE),label('Bombeo i=0 → fuera de L',0,-3.2,30,AMBER));s.wait(.4)
