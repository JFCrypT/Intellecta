"""Intellecta MD03 mathematical data transcribed from authorized course examples.
No source slides/images are redistributed. Country geometry derived from public-domain Natural Earth data."""
from itertools import combinations
K4V=list("1234"); K4E=list(combinations(K4V,2))
K5V=list("12345"); K5E=list(combinations(K5V,2))
K33V=["v1","v2","v3","u1","u2","u3"]; K33E=[(a,b) for a in K33V[:3] for b in K33V[3:]]
# Square as on course p29 (same K4; one edge rerouted around the outside).
K4S={"3":(-2.05,2.75),"2":(2.05,2.75),"4":(-2.05,-1.35),"1":(2.05,-1.35)}
K4T={"1":(0,3.7),"2":(-3,-2.45),"3":(3,-2.45),"4":(0,-.40)}
# Cube planar embedding p35: 8 vertices, 12 edges, 6 faces. Added labels for identification.
QV=[str(n) for n in range(1,9)]
QP={"1":(-2.85,3.25),"2":(2.85,3.25),"3":(2.85,-2.45),"4":(-2.85,-2.45),
    "5":(-1.26,1.66),"6":(1.26,1.66),"7":(1.26,-.91),"8":(-1.26,-.91)}
QE=[("1","2"),("2","3"),("3","4"),("4","1"),("5","6"),("6","7"),("7","8"),("8","5"),("1","5"),("2","6"),("3","7"),("4","8")]
QF=[["5","6","7","8"],["4","1","5","8"],["1","2","6","5"],["2","3","7","6"],["3","4","8","7"],["1","4","3","2"]]
# Exact class 4 p15 connectivity and vertex names, redrawn on vertical screen.
G1V=list("abcdefgh")
G1E=list(combinations("aceg",2))+[("a","b"),("b","c"),("c","d"),("d","e"),("e","f"),("f","g"),("g","h"),("h","a")]
G1P={"a":(-1.6,1.55),"c":(1.6,1.55),"e":(1.6,-1.65),"g":(-1.6,-1.65),
 "b":(0,3.45),"d":(3.35,-.05),"f":(0,-3.46),"h":(-3.35,-.05)}
# Colors as explicitly given by p16: a/e? verify assignments below.
G1COL={"a":1,"b":3,"c":2,"d":4,"e":3,"f":1,"g":4,"h":2}
G2V=list("abcdefghij")
G2E=[("a","b"),("b","d"),("d","h"),("h","j"),("j","i"),("i","g"),("g","c"),("c","a"),
     ("b","c"),("h","i"),("a","j"),("d","e"),("d","f"),("e","f"),("e","g"),("f","g")]
G2P={"a":(-3.35,1.7),"b":(-1.66,3.45),"d":(0,3.45),"h":(1.66,3.45),"j":(3.35,1.7),
     "c":(-1.66,-3.0),"g":(0,-3.0),"i":(1.66,-3.0),"e":(-.88,-.0),"f":(.88,-.0)}
G2COL3={"d":1,"g":1,"e":2,"f":3,"b":2,"c":3,"h":2,"i":3,"a":1,"j":1}
G2COL4=dict(G2COL3,j=4)
# Graph of continental South America in the lesson p5–7; French Guiana included.
MAPV=["ECU","COL","VEN","GUY","SUR","GUF","BRA","PER","BOL","CHL","PRY","ARG","URY"]
MAPE=[("ECU","COL"),("ECU","PER"),("COL","VEN"),("COL","BRA"),("COL","PER"),("VEN","GUY"),("VEN","BRA"),
      ("GUY","SUR"),("GUY","BRA"),("SUR","GUF"),("SUR","BRA"),("GUF","BRA"),("BRA","PER"),("BRA","BOL"),
      ("BRA","PRY"),("BRA","ARG"),("BRA","URY"),("PER","BOL"),("PER","CHL"),("BOL","CHL"),("BOL","ARG"),
      ("BOL","PRY"),("CHL","ARG"),("PRY","ARG"),("ARG","URY")]
# Same map coloring partition as class: blue→1, yellow→2, red→3, green→4.
MAPCOL={"VEN":1,"GUF":1,"PER":1,"ARG":1,"COL":2,"SUR":2,"BOL":2,"URY":2,"BRA":3,"CHL":3,"ECU":4,"GUY":4,"PRY":4}
# Original diagram arrangement (positioning scaled, not a new graph).
MAPXY={"ECU":(92,375),"COL":(128,336),"VEN":(176,319),"GUY":(217,333),"SUR":(236,340),"GUF":(255,341),
       "BRA":(291,472),"PER":(115,428),"BOL":(179,466),"CHL":(151,508),"PRY":(216,509),"ARG":(172,567),"URY":(224,572)}
CV=list("12345"); CE=[(CV[i],CV[(i+1)%5]) for i in range(5)]
