"""Exact dossier script: FreeCAD Python console/macro. D in mm."""
import FreeCAD as App, Part, math
L,W,H,D = 40,30,10,8
base = Part.makeBox(L,W,H)
centro = App.Vector(L/2,W/2,0)
agujero = Part.makeCylinder(D/2,H,centro)
pieza = base.cut(agujero)
V = L*W*H-math.pi*(D/2)**2*H
assert pieza.isValid()
assert len(pieza.Solids)==1
assert abs(pieza.Volume-V)<1e-6
# In macro/console with GUI: Part.show(pieza)
# Checked export (this writes STL; confirm receiving program assumes mm).
pieza.exportStl("bloque.stl")
