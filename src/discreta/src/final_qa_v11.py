from pathlib import Path
from PIL import Image
import numpy as np,hashlib,fitz,json,re,importlib
root=Path('output');counts=[0,0,0,0];eps=[];ids=[];warnings=[]
badchars={'\uFFFD','\u25A0','\u25A1','\u25AA','\u25AB','\u25AF'}
def hash(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for i in range(1,19):
 c=f'MD{i:02}';p=root/c;d=json.loads((p/'MANIFEST.json').read_text());m=importlib.import_module('cycles.'+c.lower());q=json.loads((p/'QA_TEORICA.json').read_text())
 assert q['status']=='PASS' and q['revision_v11']['status']=='PASS';assert d['qa_theory_sha256']==hash(p/'QA_TEORICA.json')
 for ep,e in d['episodes'].items():
  eps.append(ep);counts[0]+=1
  video=next((p/'media').rglob(ep+'.mp4'));assert hash(video)==e['video_sha256'];assert hash(p/'frames'/f'{ep}_00.png')==e['cover_sha256']
  for sc,source in zip(e['scenes'],m.EPISODES[ep]['scenes'],strict=True):
   assert sc['title']==source[0]
   arrays=[]
   for a,h in zip('ABC',sc['hashes']):
    img=p/'frames'/f"{ep}_{sc['scene']:02}_{a}.png";assert hash(img)==h
    v=np.asarray(Image.open(img).convert('RGB'));assert v.std()>8;arrays.append(v[:210].astype(np.float32));counts[2]+=1
   counts[1]+=1
   assert max(np.abs(arrays[0]-v).mean()for v in arrays[1:])<1.8,(ep,sc['scene'])
 for name,h in d['cheat'].items():
  assert hash(p/'frames'/name)==h;ids.append(name.split('_')[0]);counts[3]+=1
  im=np.asarray(Image.open(p/'frames'/name));assert im.shape[:2]==(1350,1080) and im.std()>8
 # Evidence: corrected PDF uses embedded font for every text run, not Helvetica substitutions.
 pdf=fitz.open(next(p.glob('*v1.1.pdf')))
 texts='\n'.join(page.get_text()for page in pdf)
 assert not (set(texts)&badchars),(c,set(texts)&badchars)
 for ep,d0 in m.EPISODES.items():
  for sc in d0['scenes']:assert sc[0] in texts,(ep,sc[0])
 d['visual_qa']={'status':'PASS preliminary','checked':'v1.1 SHA de cada imagen y vídeo, encabezados A/B/C; PDF texto Unicode sin cuadrados/sustitución. Inspección de montajes y escenas corregidas, QA audiovisual final pendiente de aprobación.'}
 (p/'MANIFEST.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
assert sorted(eps)==[f'EP{i:03}'for i in range(100,154)]
assert sorted(set(ids))==[f'CS{i:03}'for i in range(37,55)]
assert counts==[54,278,834,76],counts
pdf=fitz.open('delivery/Intellecta_Matematica_Discreta_18_ciclos_Fotogramas_v1.1.pdf')
for i,page in enumerate(pdf):
 t=page.get_text()
 assert not (set(t)&badchars),(i,set(t)&badchars)
 assert not any('Helvetica' in sp['font'] or 'ZapfDingbats' in sp['font'] for b in page.get_text('dict')['blocks'] for l in b.get('lines',[]) for sp in l['spans'] if sp['text'].strip()),(i,page.get_text())
for target in ['El caso imposible: K₅','La otra obstrucción: K₃,₃','Compuertas AND, OR y XOR','Negación y equivalencia','Comparar los símbolos']:
 pages=[p.number for p in pdf if target in p.get_text()]
 assert pages,target
 print(target,pages)
 print('glyph',target,'PASS')
print('TOTAL',counts,'pages',len(pdf),'bookmarks',len(pdf.get_toc()),'SHA',hash(Path('delivery/Intellecta_Matematica_Discreta_18_ciclos_Fotogramas_v1.1.pdf')))
for target in ['El caso imposible: K₅','La otra obstrucción: K₃,₃']:
 pg=next(p for p in pdf if target in p.get_text());pg.get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save('/tmp/'+('k5'if 'K₅'in target else'k33')+'_v11.png')
