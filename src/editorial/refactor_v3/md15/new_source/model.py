from itertools import product
BIN2=list(product((0,1),repeat=2))
BIN3=list(product((0,1),repeat=3))
BIN4=list(product((0,1),repeat=4))
def fclass(x,y,z):return (x&y)|(1-z)
def fplus(x,y,z):return (x&y)|z
def hclass(x,y):return (x|((1-((1-x)&y))&y)) & (1-(((1-x)|y)&x))
def simpl34(x,y,z):return ((x|(1-z))&y&z)|(1-(x|y))
def simpl35(x,y,z):return x|(y&((1-z)|x)&(1-x))
def bitstr(t):return ''.join(map(str,t))
