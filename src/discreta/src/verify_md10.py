import json,collections
from pathlib import Path
AL='ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
enc=lambda m,k:''.join(AL[(AL.index(x)+k)%27]for x in m)
assert len(AL)==27 and enc('HOLA',3)=='KRÑD' and enc('KRÑD',-3)=='HOLA' and enc('HOLA',1)=='IPMB'
assert all(enc(enc(AL,k),-k)==AL for k in range(27))
v=lambda m,keys,sgn=1: ''.join(AL[(AL.index(x)+sgn*AL.index(keys[i%len(keys)]))%27]for i,x in enumerate(m))
assert v('HOLA','SOL')=='ZDVS' and v('ZDVS','SOL',-1)=='HOLA'
grid=[list('ABCDE'),['F','G','H','I/J','K'],list('LMNOP'),list('QRSTU'),list('VWXYZ')]
tab={k:str(i+1)+str(j+1) for i,row in enumerate(grid)for j,k in enumerate(row)}
assert ''.join(tab[c]for c in 'HOLA')=='23343111' and tab['I/J']=='24'
q={'status':'PASS','course':'Clase 8, César mod27 pp.36–41; Vigenère pp.42–46; Polybius tabla p.49 A–Z I/J; principios generales pp.4–35','sources':['Menezes, van Oorschot, Vanstone, Handbook of Applied Cryptography, ch.1 and §7.3 https://cacr.uwaterloo.ca/hac/about/chap7.pdf','Stanford CS255 cryptography lecture notes https://crypto.stanford.edu/~dwu4/notes/CS255LectureNotes.pdf','Stanford CS106J Cryptography Polybius grid https://web.stanford.edu/class/cs106j/assignments/Assignment-05/Cryptography.pdf'],'checks':['27 alphabet offsets exhaustive reversible','Caesar HOLA KRÑD exact','Vigenere HOLA ZDVS forward/back','Polybius HOLA 23343111 and I/J ambiguity'],'note':'Keep course Spanish alphabet with Ñ for Caesar and Vigenère; distinct historical 25-cell Polybius case. Avoid false claims of modern security.'}
Path('output/MD10').mkdir(parents=True,exist_ok=True);Path('output/MD10/QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
