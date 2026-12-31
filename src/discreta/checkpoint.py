# Make a private exact checkpoint. No media from other cycles or private course PDFs.
import zipfile,sys,json,hashlib
from pathlib import Path
root=Path.cwd();c=sys.argv[1].upper();out=root/'output'/c;p=out/'MANIFEST.json';d=json.loads(p.read_text());d['qa_theory_sha256']=hashlib.sha256((out/'QA_TEORICA.json').read_bytes()).hexdigest()
if len(sys.argv)>2:d['visual_qa']={'status':'PASS preliminary','checked':sys.argv[2],'caution':'Final audiovisual QA pending explicit approval.'}
assert d.get('visual_qa',{}).get('status')=='PASS preliminary'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2));dest=root/'checkpoint'/f'Intellecta_{c}_dossier_checkpoint.zip';dest.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for p in [*list(root.glob('src/*.py')),*list(root.glob('cycles/*.py')),root/'render.py',root/'pack.py',root/'checkpoint.py',*list(out.glob('*.json')),*list(out.glob('*.pdf')),*list((out/'frames').glob('*.png')),*[p for p in (out/'media').rglob('*.mp4') if p.stem in d['episodes']]]:
  if p.is_file():z.write(p,p.relative_to(root))
print(str(dest),dest.stat().st_size,hashlib.sha256(dest.read_bytes()).hexdigest())
for p in out.glob('*.pdf'):print(p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
with zipfile.ZipFile(dest)as z:assert z.testzip() is None
