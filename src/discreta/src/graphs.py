from .style import *
from collections import Counter
from itertools import combinations,product

def pos_circle(vs,r=2.25,xc=0,yc=.15,angle=PI/2):
    return {v:np.array([xc+r*np.cos(angle+TAU*i/len(vs)),yc+r*np.sin(angle+TAU*i/len(vs)),0])for i,v in enumerate(vs)}

def graph_shapes(vs,edges,positions=None,colors=None,directed=False,weights=None,vertex_radius=.18,show_labels=True,weight_positions=None):
    p=positions or pos_circle(vs);colors=colors or {};weights=weights or {};weight_positions=weight_positions or {}
    nodes={v:Circle(radius=vertex_radius,stroke_width=2.4,stroke_color=colors.get(v,CYAN),fill_color=BG,fill_opacity=1).move_to(p[v]) for v in vs}
    labs={v:label(v,*p[v][:2],size=23,c=WHITE,w=.55) for v in vs}
    lines=[];wlabs=[];counts=Counter((a,b) if directed else tuple(sorted((a,b)))for a,b in edges);seen=Counter()
    for k,(a,b) in enumerate(edges):
        key=(a,b)if directed else tuple(sorted((a,b)));j=seen[key];seen[key]+=1
        if a==b:
            loop=Circle(radius=.39,color=CYAN,stroke_width=3).move_to(p[a]+UP*.49)
            line=loop
        else:
            d=p[b]-p[a];unit=d/np.linalg.norm(d);s=p[a]+unit*vertex_radius;t=p[b]-unit*vertex_radius
            if counts[key]>1:
                an=(j-(counts[key]-1)/2)*.87
                line=ArcBetweenPoints(s,t,angle=an if abs(an)>.01 else .1,stroke_width=4,color=EDGE)
            else:
                line=Arrow(s,t,buff=0,stroke_width=4,color=EDGE,tip_length=.22,max_tip_length_to_length_ratio=.24) if directed else Line(s,t,stroke_width=4,color=EDGE)
        lines.append(line)
        if key in weights or (a,b) in weights:
            w=weights.get(key,weights.get((a,b)));m=(p[a]+p[b])/2
            normal=np.array([-d[1],d[0],0]);normal/=max(np.linalg.norm(normal),.001)
            loc=weight_positions.get(key,m+normal*.23)
            wlabs.append(pill(str(w),*np.asarray(loc)[:2],w=.55,h=.43,c=MUTED,size=20))
    gnodes=VGroup(*nodes.values(),*(labs.values() if show_labels else []))
    return VGroup(*lines,*wlabs),gnodes,nodes,lines,p

def show_graph(s,vs,edges,sequence=(),positions=None,colors=None,directed=False,weights=None,highlight_nodes=(),caption=None,trace_kind='edges',step_label=None):
    g,n,nodes,lines,p=graph_shapes(vs,edges,positions,colors,directed,weights)
    s.play(LaggedStart(*[Create(x) for x in g],lag_ratio=.10),FadeIn(n),run_time=.95)
    if highlight_nodes:
        s.play(*[nodes[v].animate.set_fill(AMBER,opacity=.3).set_stroke(AMBER,width=4) for v in highlight_nodes],run_time=.35)
    marker=None
    if sequence:
        marker=Dot(p[sequence[0]],radius=.11,color=AMBER);s.add(marker)
        visited=set()
        for j,(a,b) in enumerate(zip(sequence,sequence[1:]),1):
            choices=[k for k,e in enumerate(edges) if e==(a,b) or (not directed and e==(b,a))]
            if not choices:raise ValueError((a,b,edges))
            k=next((k for k in choices if k not in visited),choices[0]);visited.add(k)
            s.play(marker.animate.move_to(p[b]),lines[k].animate.set_color(AMBER).set_stroke(width=6),nodes[b].animate.set_fill(CYAN,opacity=.28),run_time=.27)
    if caption:s.play(FadeIn(label(caption,0,-3.55,26,AMBER,7.65)),run_time=.3)
    s.wait(.35)
    return g,n
def rotating_cube(s):
    # Actual 3D model: vertices of Q3 in R^3, 12 edges at Hamming distance 1.
    # Animate an orthographic projection of a 3D model under SO(3); every arrow/edge follows the same rotation.
    # This is a true spatial model, not a 2D camera rotation.
    coords=np.array(list(product([-1.,1.],repeat=3)))
    ed=[(i,j)for i,j in combinations(range(8),2)if np.count_nonzero(coords[i]!=coords[j])==1]
    z=ValueTracker(0)
    def obj():
        a=z.get_value();b=.48+.22*np.sin(a*.8)
        Rz=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
        Rx=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]])
        q=coords@Rz.T@Rx.T
        pp={i:np.array([1.3*q[i,0],1.3*q[i,1]+.2,0]) for i in range(8)}
        line=VGroup(*[Line(pp[i],pp[j],stroke_width=3.5,color=AMBER if i==7 or j==7 else EDGE) for i,j in sorted(ed,key=lambda ij:(q[ij[0],2]+q[ij[1],2])/2)])
        nodes=VGroup(*[Dot(pp[i],radius=.11+.045*(q[i,2]+1.8)/3.6,color=AMBER if i==7 else CYAN) for i in np.argsort(q[:,2])])
        return VGroup(line,nodes)
    g=always_redraw(obj);s.add(g)
    s.play(z.animate.set_value(1.9),run_time=2.7,rate_func=linear)
    s.play(FadeIn(label('8 vértices · 12 aristas · grado 3',0,-3.55,27,AMBER)),run_time=.35);s.wait(.35)
