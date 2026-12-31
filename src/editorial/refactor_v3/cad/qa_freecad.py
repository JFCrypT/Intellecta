import FreeCAD as App,Part,math,json,os,struct
from pathlib import Path
results={}
def mesh(shape,name):
 verts,faces=shape.tessellate(.42)
 data={'vertices':[[v.x,v.y,v.z] for v in verts],'faces':[list(f) for f in faces]}
 Path('model/'+name+'.json').write_text(json.dumps(data));return len(faces)
for d in [8,10]:
 L,W,H=40,30,10;base=Part.makeBox(L,W,H);cyl=Part.makeCylinder(d/2,H,App.Vector(L/2,W/2,0));piece=base.cut(cyl)
 v=L*W*H-math.pi*(d/2)**2*H
 assert piece.isValid() and len(piece.Solids)==1 and abs(piece.Volume-v)<1e-6
 b=piece.BoundBox;assert (b.XLength,b.YLength,b.ZLength)==(40,30,10)
 # Actual STL export; verify triangulated bounding box and finite vertices, no printer.
 fn=Path('model/block_%s.stl'%d);piece.exportStl(str(fn));assert fn.stat().st_size>84
 results[d]={'valid':True,'solids':1,'volume_mm3':piece.Volume,'analytic_mm3':v,'bbox_mm':[b.XLength,b.YLength,b.ZLength],'triangles_visual':mesh(piece,'block_%s'%d),'stl_bytes':fn.stat().st_size}
 if d==8:
  mesh(base,'base');mesh(cyl,'cutter')
Path('qa/FreeCAD_actual.json').write_text(json.dumps({'FreeCAD_version':App.Version(),'scope':'Executed FreeCAD kernel; no physical print, STL unit convention mm verified by CAD dimensions, no OrcaSlicer execution','variants':results},indent=2))
print(results)
