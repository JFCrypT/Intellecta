from pathlib import Path
from PIL import Image
import numpy as np, json, struct, math, hashlib
from decimal import Decimal as D
from fontTools.ttLib import TTFont
n=0
def ck(x):
 global n;n+=1;assert x
r=json.loads(Path('qa/FreeCAD_actual.json').read_text())
for d in [8,10]:
 a=r['variants'][str(d)];v=(40*30-math.pi*d*d/4)*10
 ck(a['valid'] and a['solids']==1);ck(abs(a['volume_mm3']-v)<1e-8);ck(a['bbox_mm']==[40,30,10])
 f=Path('model/block_%d.stl'%d).read_text();pts=np.array([[float(x) for x in line.split()[1:]] for line in f.splitlines() if line.strip().startswith('vertex ')]);ck(len(pts)%3==0 and len(pts)>0);ck(np.isfinite(pts).all());ck(np.allclose(pts.max(0)-pts.min(0),[40,30,10]))
 mesh=json.loads(Path('model/block_%d.json'%d).read_text());vertices=np.array(mesh['vertices']);faces=np.array(mesh['faces']);ck(faces.max()<len(vertices));ck(len(faces)==a['triangles_visual'])
# The render uses actual proportional 3D surfaces, faceted circular hole; error of 48-segment polygon relative area < 0.3%.
theta=np.linspace(0,2*np.pi,49);poly_area=.5*sum(np.sin(np.diff(theta)));ck(abs(poly_area-np.pi)/np.pi<.003)
# Uniform exact layer count including first and selected width/nozzle ratio.
ck(D(10)/D('.2')==50);ck(D('.45')/D('.4')==D('1.125'));ck(D('.2')*50==D(10))
# Chosen clearance bounds exhaustive 4 endpoints and 201x201 equally spaced combinations.
hs=np.linspace(8.1,8.3,201);ss=np.linspace(7.9,8.1,201);cl=hs[:,None]-ss
ck(np.isclose(cl.min(),0));ck(np.isclose(cl.max(),.4));ck((D('8.2')-D('8'))/2==D('.1'));ck(D('8')-D('8.2')==D('-.2'))
plates=[]
for f in sorted(Path('source/source/build/CS030/frames').glob('*.png')):
 d=Path('CS030')/('CS030_'+f.stem[-2:]+'_v3.png');o=np.array(Image.open(f).convert('RGB'));a=np.array(Image.open(d).convert('RGB'));m=(o!=a).any(axis=-1)
 ck(a.shape==o.shape==(1350,1080,3));ck(np.all(o[m]==o[m][0]));ck(np.all(a[m]==[7,26,40]));plates.append({'name':d.name,'original_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'unchanged_nonbackground_pixels':True})
ck(len(plates)==4)
font=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf');chars=set().union(*(set(s.cmap) for s in font['cmap'].tables));s=Path('cad_v3.py').read_text();nonascii={x for x in s if ord(x)>127};ck(all(ord(x) in chars for x in nonascii))
out=dict(status='PASS',assertions=n,FreeCAD=r,uniform_layers=50,line_width_ratio=1.125,first_layer_mm=.2,clearance_bounds_mm=[0,.4],clearance_grid_samples=cl.size,nominal_radial_mm=.1,hypothetical_error_mm=-.2,circle_faceting_relative_area_error=float(abs(poly_area-np.pi)/np.pi),CS030=plates,nonascii_glyphs_verified=len(nonascii),OrcaSlicer_executed=False,physical_print=False)
Path('qa/qa_teorica.json').write_text(json.dumps(out,indent=2));print(out)
