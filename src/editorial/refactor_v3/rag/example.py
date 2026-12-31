import numpy as np
ids = ["D1","D2","D3"]
E = np.array([[2,1,0],[1,0,2],[0,0,1]])
assert E.shape == (3,3)
q = np.array([1,1,0])
En = E/np.linalg.norm(E,axis=1,keepdims=True)
qn = q/np.linalg.norm(q)
s = En @ qn
top = np.argsort(-s)[:2]
facts = {"alarma térmica":("35 °C","D1"),
         "muestreo":("2 s","D2"),
         "bomba":("12 V","D3")}
def responder(campo):
    if campo not in facts:
        return "Sin evidencia"
    valor, doc = facts[campo]
    return f"{valor} [{doc}]"
