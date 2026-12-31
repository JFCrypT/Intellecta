import sys,importlib,re,json,subprocess,hashlib,io
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
ROOT=Path(__file__).resolve().parent
cycle=sys.argv[1].upper();module=importlib.import_module('cycles.'+cycle.lower());out=ROOT/'output'/cycle;frames=out/'frames';frames.mkdir(exist_ok=True)
log=(ROOT/'logs'/f'{cycle}_render.log').read_text()
FONT='/usr/share/fonts/truetype/artifacts/inter/'
def font(s,b=False):return ImageFont.truetype(FONT+('Inter_700Bold.ttf' if b else 'Inter_400Regular.ttf'),s)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def wrap(draw,text,f,width):
    words=text.split();rows=[];line=''
    for w in words:
        if line and draw.textlength(line+' '+w,font=f)>width:rows.append(line);line=w
        else:line=(line+' '+w).strip()
    if line:rows.append(line)
    return rows
def snapshot(video,k,dest):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{k/12:.6f}','-i',str(video),'-frames:v','1',str(dest)],check=True)
def fmt(s):return s.replace('₁','1').replace('₂','2').replace('₃','3').replace('₄','4').replace('₅','5').replace('ₙ','n').replace('ₘ','m').replace('δ','delta')
def draw_plate(cheat,plate,i,n):
    im=Image.new('RGB',(1080,1350),'#071c29');d=ImageDraw.Draw(im)
    col='#f5f2e9';cyan='#0ed6c2';amber='#ffc66a';muted='#b5c7d0';grid='#285264'
    d.line((60,70,60,106,87,106),fill=cyan,width=7);d.line((78,85,78,121,105,121),fill=col,width=7);d.text((125,74),'INTELLECTA',font=font(33,True),fill=col)
    d.text((1000,78),f"{cheat['id']} · {i}/{n}",font=font(29,True),fill=cyan,anchor='ra')
    d.line((58,144,1022,144),fill=grid,width=3)
    title=plate['title'];tf=font(48,True)
    while d.textlength(title,font=tf)>960:tf=font(tf.size-1,True)
    d.text((58,170),title,font=tf,fill=cyan)
    y=240
    # Use a cropped central diagram from the actual corresponding scene, if specified.
    example=plate.get('frame')
    if example:
        p=frames/example
        if p.exists():
            pic=Image.open(p).convert('RGB').crop((0,360,720,945));pic.thumbnail((820,276));im.paste(pic,((1080-pic.width)//2,y));y+=pic.height+18
    rows=plate['rows']
    body=font(31);head=font(28,True)
    def required(b):
        return sum(46+len(wrap(d,t,b,900))*(b.size+7)+24 for _,t in rows)
    while y+required(body)>1240 and body.size>22:body=font(body.size-1)
    for h,t in rows:
        lines=wrap(d,t,body,900);height=44+len(lines)*(body.size+7)+21
        d.rounded_rectangle((58,y,1022,y+height),radius=20,fill='#0d2938',outline=grid,width=2)
        d.text((83,y+13),h,font=head,fill=amber)
        for j,line in enumerate(lines):d.text((83,y+49+j*(body.size+7)),line,font=body,fill=col)
        y+=height+14
    if y>1260:raise RuntimeError(('cheat overflow',cheat['id'],i,y))
    d.line((58,1278,1022,1278),fill=grid,width=3)
    d.text((540,1310),'CONOCIMIENTO EN MOVIMIENTO · GUARDÁ PARA REPASAR',font=font(21,True),fill=muted,anchor='mm')
    p=frames/f"{cheat['id']}_{i:02}.png";im.save(p);return p
manifest={'cycle':cycle,'episodes':{},'cheat':{},'status':'previsualización – pendiente de aprobación'}
for ep,d in module.EPISODES.items():
    videos=list((out/'media').rglob(ep+'.mp4'));assert len(videos)==1,videos;video=videos[0]
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames,width,height,r_frame_rate','-of','json',str(video)]))['streams'][0]
    assert (probe['width'],probe['height'],probe['r_frame_rate'])==(720,1280,'12/1')
    maxnum=int(probe['nb_read_frames']);marks={}
    for i,t,x in re.findall(r'MARK '+ep+r' (\d+) (START|END) ([\d.]+)',log):marks.setdefault(int(i),{})[t]=round(float(x)*12)
    assert len(marks)==len(d['scenes'])
    rec={'video_sha256':digest(video),'frames':maxnum,'scenes':[],'hook':d['hook'],'question':d['question'],'rehook':d['rehook']}
    p=frames/f'{ep}_00.png';snapshot(video,0,p);rec['cover_sha256']=digest(p)
    for i in range(1,len(d['scenes'])+1):
        a=marks[i]['START'];b=min(marks[i]['END'],maxnum);assert b-a>=10
        # A: early motion, B: progressing, C: settled; exact frame extraction.
        ix=[a+max(1,round((b-a)*t)) for t in (.20,.52,.90)]
        for j,k in enumerate(ix):
            p=frames/f'{ep}_{i:02}_{"ABC"[j]}.png';snapshot(video,min(k,b-1),p)
            im=Image.open(p).convert('RGB');assert im.size==(720,1280)
            import numpy as np
            assert np.asarray(im).std()>8,(ep,i,k)
        rec['scenes'].append({'scene':i,'title':d['scenes'][i-1][0],'frames':ix,'hashes':[digest(frames/f'{ep}_{i:02}_{a}.png') for a in 'ABC']})
    manifest['episodes'][ep]=rec
cheat=module.CHEAT
for i,plate in enumerate(cheat['plates'],1):
    path=draw_plate(cheat,plate,i,len(cheat['plates']));manifest['cheat'][path.name]=digest(path)
manifest['qa_theory_sha256']=digest(out/'QA_TEORICA.json')
(out/'MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
pdf=out/f'Intellecta_{cycle}_Fotogramas_Manim_v1.0.pdf'
c=canvas.Canvas(str(pdf),pagesize=(816,510),pageCompression=1);c.setTitle(f'Intellecta | {cycle} | revisión visual previa')
def header(s,sub):
    c.setFillColorRGB(.03,.11,.16);c.rect(0,0,816,510,fill=1,stroke=0);c.setFont('Helvetica-Bold',18);c.setFillColorRGB(.05,.84,.76);c.drawString(22,484,s[:92]);c.setFont('Helvetica',11);c.setFillColorRGB(.89,.93,.95);c.drawString(22,469,sub[:125])
def pic(path,x,y,w,h):
    b=io.BytesIO();Image.open(path).convert('RGB').save(b,'JPEG',quality=86,subsampling=1,optimize=True);b.seek(0);c.drawImage(ImageReader(b),x,y,w,h,preserveAspectRatio=True,anchor='c')
header(f'INTELLECTA | {cycle} | {cheat["title"]}','Fotogramas reales Manim v1.0; revisión previa; no es el máster final.')
for j,(ep,d) in enumerate(module.EPISODES.items()):
    x=28+j*264;pic(frames/f'{ep}_00.png',x,40,224,398);c.drawCentredString(x+112,23,ep)
c.showPage()
for ep,d in module.EPISODES.items():
    header(f'{ep} | {d["title"]}', 'Guion editorial: pregunta, gancho, regancho. Narración a ajustar al máster.')
    y=421
    for title,key in [('Gancho','hook'),('Pregunta conductora','question'),('Regancho','rehook')]:
        c.setFillColorRGB(.05,.84,.76);c.setFont('Helvetica-Bold',15);c.drawString(30,y,title);y-=27
        c.setFont('Helvetica',14);c.setFillColorRGB(.96,.94,.90)
        s=d[key];line=''
        for w in s.split():
            if c.stringWidth(line+' '+w,'Helvetica',14)>736:c.drawString(30,y,line);y-=21;line=w
            else:line=(line+' '+w).strip()
        if line:c.drawString(30,y,line);y-=42
    c.showPage()
    for i,sc in enumerate(d['scenes'],1):
        header(f'{ep} | Escena {i}/{len(d["scenes"])} | '+sc[0],'Fotogramas reales de inicio, evolución y cierre')
        for j,a in enumerate('ABC'):
            x=28+j*264;pic(frames/f'{ep}_{i:02}_{a}.png',x,38,225,400);c.setFont('Helvetica',11);c.drawCentredString(x+112,21,f'Fotograma {i:02}{a}')
        c.showPage()
for i,pl in enumerate(cheat['plates'],1):
    header(f'{cheat["id"]} | {cheat["title"]}',f'Lámina {i}/{len(cheat["plates"])} · ficha completa estática; sin música')
    pic(frames/f'{cheat["id"]}_{i:02}.png',200,12,416,439);c.showPage()
c.save();print(pdf,pdf.stat().st_size);print('Verified',len(manifest['episodes']),len(manifest['cheat']),sum(len(x['scenes']) for x in manifest['episodes'].values()))
