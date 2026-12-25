"""Extract only the changed pages from the complete, verified cycle PDFs."""
from pathlib import Path
import json,hashlib
import fitz
from PIL import Image,ImageChops
ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/'build/review3'
old=json.loads((ROOT/'docs/APROBACION_VISUAL_LOTES_20261224_v2.json').read_text())
new=json.loads((ROOT/'docs/APROBACION_VISUAL_LOTES_20261224_v3.json').read_text())
previous={f['sha256'] for c in old['cycles'].values() for f in c['frames']}
diff=[(c['filename'],i,f) for c in new['cycles'].values() for i,f in enumerate(c['frames']) if f['sha256'] not in previous]
groups=[
 ('01_Arduino_BJT_MOSFET',['EP050','EP044','EP047']),
 ('02_Filtros_Purdue_PWM_Hodge',['EP031','EP025','EP009','CS010','EP016']),
 ('03_Demas_correcciones',['EP042','EP039','EP002','EP004','EP005','EP006','EP010','EP033','EP043','EP046']),
]
reports=[]
seen=[]
for title,ids in groups:
 doc=fitz.open();toc=[];records=[]
 for ep in ids:
  pages=[(name,i,f) for name,i,f in diff if f['episode']==ep]
  assert pages,ep
  toc.append([1,ep,len(doc)+1])
  for name,i,f in pages:
   with fitz.open(BUILD/'pdf'/name) as source:
    doc.insert_pdf(source,from_page=i,to_page=i)
   records.append(f);seen.append(f['sha256'])
 doc.set_toc(toc);doc.set_metadata({'title':'Intellecta v3.0 — cambios '+title,'author':'Intellecta'})
 dest=BUILD/'pdf'/('Cambios_v3_'+title+'.pdf')
 doc.save(dest,garbage=4,deflate=True);doc.close()
 with fitz.open(dest) as r:
  for i,f in enumerate(records):
   p=BUILD/f['episode']/f['file'] if f['episode'].startswith('CS') else BUILD/'frames'/f['episode']/f['file']
   pix=fitz.Pixmap(r,r.get_page_images(i)[0][0])
   assert ImageChops.difference(Image.open(p).convert('RGB'),Image.frombytes('RGB',(pix.width,pix.height),pix.samples)).getbbox() is None
 reports.append({'filename':dest.name,'pages':len(records),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'bytes':dest.stat().st_size,'frames':records})
 print(dest.name,len(records),dest.stat().st_size)
assert sorted(seen)==sorted(f['sha256'] for _,_,f in diff)
(BUILD/'cambios_v3_manifest.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2)+'\n')
