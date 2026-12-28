from pathlib import Path
import tempfile,os,math
with tempfile.TemporaryDirectory() as t:
 os.chdir(t)
 # Código central mostrado, EP079/03 y EP079/05; ejecutar con FreeCAD Python.
 import FreeCAD as App, Part
 import math
 L,W,H,D=40,30,10,8
 base=Part.makeBox(L,W,H)
 centro=App.Vector(L/2,W/2,0)
 agujero=Part.makeCylinder(D/2,H,centro)
 pieza=base.cut(agujero)
 V=L*W*H-math.pi*(D/2)**2*H
 assert pieza.isValid()
 assert len(pieza.Solids)==1
 assert abs(pieza.Volume-V)<1e-6
 Part.show(pieza)
 pieza.exportStl("bloque.stl")
 assert Path("bloque.stl").stat().st_size>84
 assert all(math.isclose(a,b) for a,b in zip((pieza.BoundBox.XLength,pieza.BoundBox.YLength,pieza.BoundBox.ZLength),(L,W,H)))
 assert not pieza.isInside(App.Vector(20,15,5),1e-8,False)
 assert pieza.isInside(App.Vector(1,1,5),1e-8,False)
 print('PASS código escena, FreeCAD',App.Version()[:3],pieza.Volume,Path('bloque.stl').stat().st_size)
 for d in (8,10):
  res=base.cut(Part.makeCylinder(d/2,H,centro))
  # cálculo independiente volumen mediante área transversal
  esperado=H*(L*W-math.pi*d*d/4)
  assert res.isValid() and len(res.Solids)==1 and math.isclose(res.Volume,esperado,abs_tol=1e-8)
  assert not res.isInside(App.Vector(20,15,5),1e-8,False)
  print('PASS variante',d,res.Volume)
