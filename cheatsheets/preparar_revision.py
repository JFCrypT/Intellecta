import hashlib,json,zipfile,re
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader
from PIL import Image
root=Path(__file__).resolve().parent
SHA=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
titles=["Filtros activos","Amplificadores operacionales","Tabla de Laplace","Álgebra de bloques","Sistemas de primer y segundo orden","PID y Ziegler–Nichols","PLC: Ladder y ST","Compuertas lógicas","Circuitos RC, RL y RLC","PWM","UART, SPI, I²C y CAN","Criptografía","TCP/IP","Activaciones en redes neuronales"]
dests=[]
for i,title in enumerate(titles,1):
    cs=f"CS{i:03}";p=root/cs
    d=json.loads((p/"MANIFEST_REVISION.json").read_text())
    assert (p/"QA.md").is_file()
    for x in d["archivos"]:
        assert SHA(p/x["nombre"])==x["sha256"]
    dests.append((cs,title,d))
pdf=root/"Intellecta_14_cheat_sheets_revision.pdf"
c=Canvas(str(pdf),pagesize=(1080,1350),pageCompression=1)
c.setTitle("Intellecta: 14 cheat sheets — revisión visual")
c.setAuthor("Intellecta")
page=1
index=[]
for cs,title,m in dests:
    c.bookmarkPage(cs)
    c.addOutlineEntry(cs+" – "+title,cs,0,False)
    index.append({"id":cs,"titulo":title,"pagina_inicio":page,"paginas":len(m["archivos"])})
    for x in m["archivos"]:
        c.drawImage(ImageReader(str(root/cs/x["nombre"])),0,0,width=1080,height=1350)
        c.showPage();page+=1
c.save()
assert len(PdfReader(str(pdf)).pages)==53
zip_path=root/"Intellecta_CS001-CS014_reserva_candidatas.zip"
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
    for file in sorted(root.glob("CS*/*")):
        if file.is_file() and file.name not in ["CS001_contacto.png"] and not file.name.endswith("_contacto.png"):
            z.write(file,str(file.relative_to(root)))
    for name in ["style.py","control_style.py","QA_control.py","validar_reserva.py","preparar_revision.py"]:
        z.write(root/name,name)
    z.writestr("INDICE.json",json.dumps(index,ensure_ascii=False,indent=2))
    z.writestr("ESTADO.txt","53 candidatas privadas de 14 IDs, vistas para aprobación visual; todavía no publicadas. No subir PNG a Git. Fuentes y verificadores incluidos.\n")
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None
    for cs,title,m in dests:
        for x in m["archivos"]:
            assert hashlib.sha256(z.read(cs+"/"+x["nombre"])).hexdigest()==x["sha256"]
print(json.dumps({"pdf":str(pdf),"pdf_bytes":pdf.stat().st_size,"pdf_sha":SHA(pdf),"zip":str(zip_path),"zip_bytes":zip_path.stat().st_size,"zip_sha":SHA(zip_path),"indice":index},ensure_ascii=False))
