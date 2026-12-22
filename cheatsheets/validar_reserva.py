from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import hashlib,json,re,sys,zipfile,os
root=Path(__file__).resolve().parent
SHA=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def validar(cs):
 p=root/cs; im=[]
 for f in sorted(p.glob("*.png")):
  if re.fullmatch(cs+r"_\d+\.png",f.name):
   with Image.open(f) as x:
    x.verify()
   with Image.open(f) as x:
    assert x.size==(1080,1350) and x.mode=="RGB",(f,x.size,x.mode)
   assert f.stat().st_size<8*1024*1024
   im.append(f)
 assert im and len(im)<=10,(cs,len(im))
 assert [int(f.stem.split("_")[-1]) for f in im]==list(range(1,len(im)+1)),(cs,im)
 manifest={"id":cs,"version":"v1.0","estado":"candidata para aprobación visual; no publicar","archivos":[{"nombre":f.name,"sha256":SHA(f),"bytes":f.stat().st_size} for f in im],"formato":"1080x1350 RGB PNG","pruebas":"Ver QA técnico de cada carpeta. Control de formato, tamaño, integridad y orden completo."}
 (p/"MANIFEST_REVISION.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 # Vista de contacto en alta resolución para revisión general, no publicación.
 columns=min(3,len(im)); rows=(len(im)+columns-1)//columns; thumb=(480,600)
 sheet=Image.new("RGB",(columns*thumb[0],rows*thumb[1]),"#0B202B")
 for i,f in enumerate(im):
  with Image.open(f) as x:sheet.paste(x.resize(thumb,Image.Resampling.LANCZOS),(i%columns*thumb[0],i//columns*thumb[1]))
 sheet.save(p/f"{cs}_contacto.png",optimize=True)
 return manifest
for cs in sys.argv[1:]:
 print(json.dumps(validar(cs),ensure_ascii=False))
