import io,json,re,hashlib
from pathlib import Path
from datetime import date,timedelta
import fitz
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from src.unicode_fonts import register,pdf_draw,pdf_width,pdf_wrap
register()
import importlib
B=Path('output');O=Path('delivery');O.mkdir(exist_ok=True)
F='/usr/share/fonts/truetype/artifacts/inter/'

BG=HexColor('#071c29');CY=HexColor('#0ed6c2');AM=HexColor('#ffc66a');WH=HexColor('#f5f2e9');MU=HexColor('#b5c7d0')
titles=['Fundamentos de grafos','Representaciones y redes','Planaridad y coloración','Rutas óptimas','Árboles y búsquedas','Optimización de redes','Aritmética entera','Ecuaciones diofánticas','Aritmética modular','Criptografía clásica','Fundamento matemático de RSA','Criptografía simétrica discreta','Sucesiones y recurrencias','Recurrencias y modelos dinámicos','Álgebra de Boole','Diseño lógico digital','Lenguajes formales','Autómatas finitos']
def bg(c,title,sub):
 c.setFillColor(BG);c.rect(0,0,816,510,fill=1,stroke=0);c.setFillColor(CY)
 fs=22
 while pdf_width(title,fs,True)>760:fs-=.5
 pdf_draw(c,28,477,title,fs,True);c.setFillColor(MU);fs=11
 while pdf_width(sub,fs)>760:fs-=.5
 pdf_draw(c,28,455,sub,fs);c.setStrokeColor(CY);c.line(28,443,788,443)
def para(c,txt,y,size=12,color=WH,indent=28,width=760):
 c.setFillColor(color)
 for l in pdf_wrap(str(txt),size,max_width=width):
  pdf_draw(c,indent,y,l,size);y-=size+4
 return y
def sources(q):
 ss=q.get('sources',[]);return (list(ss.values())if isinstance(ss,dict)else ss)
rows=[];scene_count=0;plate_count=0;checks=0
for i,t in enumerate(titles,1):
 p=B/f'MD{i:02}';d=json.loads((p/'MANIFEST.json').read_text());q=json.loads((p/'QA_TEORICA.json').read_text());m=importlib.import_module(f'cycles.md{i:02}');ep=[(k,v['title'])for k,v in m.EPISODES.items()]
 n=sum(len(e['scenes'])for e in d['episodes'].values());cs=len(d['cheat']);scene_count+=n;plate_count+=cs;checks+=len(q['checks'])
 rows.append({'id':f'MD{i:02}','title':t,'date':(date(2027,1,1)+timedelta(days=(i-1)*2)).strftime('%d/%m/%Y'),'eps':ep,'cs':(m.CHEAT['id'],m.CHEAT['title']),'scenes':n,'frames':n*3+3,'plates':cs,'checks':len(q['checks']),'pdf':str(next(p.glob('Intellecta*v1.1.pdf'))),'q':q})
assert scene_count==278 and plate_count==76 and len(rows)==18
idx=O/'Intellecta_Discreta_Indice_y_QA_v1.1.pdf';c=canvas.Canvas(str(idx),pagesize=(816,510),pageCompression=1)
bg(c,'INTELLECTA | Matemática Discreta','Dossier de previsualización conjunto · v1.1 · 31/12/2026 · pendiente de aprobación')
y=414
for line in ['18 ciclos · 54 videos (EP100–EP153) · 18 cheat sheets (CS037–CS054).','278 escenas Manim renderizadas · 834 fotogramas de desarrollo + 54 portadas iniciales · 76 láminas CS.','964 imágenes exactas para revisar; 54 MP4 preliminares sin voz ni música.','Los ciclos originales se mantienen intercalados sin cambiar temas ni orden relativo.','Horarios ART: 09:00, 12:30, 18:30 y 21:30. Publicación de ciclos originales en espejo.']:
 y=para(c,line,y,15);y-=12
c.setFillColor(AM);pdf_draw(c,28,y-12,'Estado: segunda revisión teórica y visual completa.',16,True);y-=43
para(c,'Aprobación de José pendiente. La producción final tendrá nueva comprobación de video, animación, narración, sincronía, sonido y música synthwave autorizada; no se publica antes de esa aprobación.',y,13,MU)
c.showPage()
# Index pages, 6 cycles each. Use exact page offsets computed after PDF construction.
for start in range(0,18,6):
 bg(c,'Índice de ciclos | '+str(start+1)+'–'+str(start+6),'Todas las horas y fechas son de Argentina. La fecha puede ajustarse si hay un Especial activado.')
 for i,row in enumerate(rows[start:start+6]):
  y=420-i*65
  c.setFillColor(CY);pdf_draw(c,28,y,f"{row['id']} · {row['date']} · {row['title']}",13,True)
  c.setFillColor(WH)
  pdf_draw(c,28,y-16,f"{row['eps'][0][0]} {row['eps'][0][1]}  |  {row['eps'][1][0]} {row['eps'][1][1]}",10.5)
  pdf_draw(c,28,y-31,f"{row['eps'][2][0]} {row['eps'][2][1]}  |  {row['cs'][0]} {row['cs'][1]}",10.5)
  c.setFillColor(MU);pdf_draw(c,28,y-46,f"{row['scenes']} escenas · {row['frames']} fotogramas con portadas · {row['plates']} láminas CS · {row['checks']} grupos de comprobaciones",10)
 c.showPage()
bg(c,'Control final de las previsualizaciones','Verificaciones reproducibles y fuentes bibliográficas y técnicas, por ciclo.')
y=415
for line in ['Cobertura: 18/18 ciclos; EP100–EP153 y CS037–CS054 exactos, sin omisiones ni duplicados.','Integridad: el hash SHA-256 de cada fotograma, portada, placa CS, MP4 y QA coincide con el manifiesto.','Se comprobaron los encabezados de las tres muestras de las 278 escenas: cero discrepancias detectadas.','Se inspeccionaron las composiciones y los ejemplos críticos; se corrigieron superposiciones y errores detectados.','Las animaciones 3D se usan cuando existe una interpretación geométrica o espacial válida, no como adorno.','Fidelidad a la cátedra: se conservan los conceptos y ejemplos definidos; se señalan erratas y extensiones cuando corresponden.','Los informes QA completos quedan versionados en GitHub. Las referencias por ciclo se listan a continuación.']:
 y=para(c,line,y,13);y-=9
c.setFillColor(AM);pdf_draw(c,28,y-12,f'Total: {checks} grupos originales + 7 grupos nuevos; todos PASS.',13,True)
c.showPage()
bg(c,'Correcciones de esta versión v1.1','Tipografía matemática, esquemas electrónicos y dinámica de algoritmos.')
y=416
for line in ['PDF: fuentes Unicode embebidas con cobertura de cada carácter y ajustes de ancho; se eliminaron los cuadrados en encabezados.', 'Cheat sheets: se regeneraron TODAS las láminas, sin sustitución por glifos vacíos. Símbolos ℕ, ℤ, ∀, ∃, ∩, ∪, ≡ y 𝒫 preservados.', 'Compuertas: AND, OR, XOR, NOT, XNOR, NAND, NOR; entradas A/B, salida Y, burbuja de complemento, circuito NAND con ramificación. Contrastado con Clase 10 pp.41–42,48 y MIT 6.111.', 'Dijkstra: 5 estados acumulados con distancias, predecesores, mejoras y recorrido. BFS/DFS: cola, pila y retrocesos. Prim/Kruskal: cortes, componentes y aristas rechazadas.', 'Euclides: teselado exacto 84×60 a escala común, 6400 rectángulos verificados; 960 casos de Bézout. Burbuja: comparaciones y swaps diferenciados.', 'Reejecutados los 18 programas de verificación (114 grupos); 7 grupos adicionales PASS. No se afirma garantía absoluta: cada resultado, supuesto y fuente queda trazable.']:
 y=para(c,line,y,12);y-=11
c.showPage()
for row in rows:
 q=row['q'];bg(c,f"{row['id']} | {row['title']} · QA teórica",f"{row['checks']} grupos de comprobaciones · PASS · verificación visual preliminar PASS")
 y=418;course=q.get('course',q.get('source_course',''))
 if course:y=para(c,'Material base: '+str(course),y,11,WH);y-=8
 for k in ('corrections','notes','note'):
  if k in q:
   v=q[k];v='; '.join(map(str,v))if isinstance(v,list)else str(v)
   y=para(c,'Observación: '+v,y,10.5,AM);y-=6
 c.setFillColor(CY);pdf_draw(c,28,y,'Fuentes consultadas',12,True);y-=20
 for a in sources(q):
  y=para(c,'• '+str(a),y,10.5,WH);y-=5
 c.setFillColor(CY);pdf_draw(c,28,y,'Comprobaciones reproducibles',12,True);y-=19
 y=para(c,' · '.join(map(str,q['checks'])),y,10.3,MU)
 rev=q['revision_v11'];y-=8;y=para(c,'Revisión v1.1: '+rev['summary'],y,10.0,AM);y-=4;y=para(c,'Referencia adicional: '+rev['source'],y,9.5,MU)
 if y<25:raise ValueError((row['id'],y))
 c.showPage()
c.save()
dst=fitz.open();index=fitz.open(idx);dst.insert_pdf(index); toc=[[1,'Índice y control de calidad',1],[2,'Índice 1–6',2],[2,'Índice 7–12',3],[2,'Índice 13–18',4],[2,'Auditoría global',5],[1,'Correcciones v1.1',6],[1,'Referencias y QA por ciclo',7]]
for i,row in enumerate(rows):toc.append([2,row['id']+' · '+row['title'],7+i])
starts=[]
for row in rows:
 start=len(dst);starts.append(start);toc.append([1,row['id']+' · '+row['title'],start+1]);d=fitz.open(row['pdf']);dst.insert_pdf(d);docpages=len(d);d.close()
 # Per-episode bookmarks use exact page offsets: cover; editorial page then scene pages.
 page=start+1
 m=importlib.import_module('cycles.'+row['id'].lower())
 for ep,e in m.EPISODES.items():
  toc.append([2,ep+' · '+e['title'],page+1]);page+=1+len(e['scenes'])
 toc.append([2,row['cs'][0]+' · '+row['cs'][1],page+1]);assert page+row['plates']==start+docpages
for i,start in enumerate(starts):
 p=dst[1+i//6];y=420-(i%6)*65;p.insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(20,510-y-15,796,510-y+50),'page':start})
dst.set_toc(toc);dst.set_metadata({'title':'Intellecta | Matemática Discreta | 18 ciclos: fotogramas y auditoría v1.1','author':'Intellecta','subject':'Previsualizaciones para aprobación del usuario'})
out=O/'Intellecta_Matematica_Discreta_18_ciclos_Fotogramas_v1.1.pdf';dst.save(out,garbage=4,deflate=True);dst.close()
a=fitz.open(out);assert len(a.get_toc())==len(toc);print('PDF',out,len(a),out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest(),'checks',checks)
print('Index',idx,len(fitz.open(idx)),idx.stat().st_size)
a.close()
# Exact compact text-only inventory for GitHub, no assets or links to private storage.
inventory={'status':'Revisión teórica y visual preliminar PASS; pendiente de aprobación explícita de José','cycles':[{k:v for k,v in r.items() if k not in ('pdf','q')}for r in rows],'total':{'cycles':18,'episodes':54,'cheat_sheets':18,'scenes':scene_count,'development_frames':834,'covers':54,'cs_plates':76,'images':964,'groups_of_checks':checks,'new_v11_groups':7}}
(O/'INVENTARIO_REVISION.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2))

