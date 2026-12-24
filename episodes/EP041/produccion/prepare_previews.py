from pathlib import Path
import textwrap,hashlib,json
from PIL import Image
P=Path(__file__).resolve().parent; root=P.parent
text=(P/'GUION.md').read_text()
segments=[l for l in text.splitlines() if l and not l.startswith('#')]
ts=0.; n=0; out=[]; meta=[]
def tc(t):
    x=round(t*1000);h,x=divmod(x,3600000);m,x=divmod(x,60000);s,ms=divmod(x,1000);return f'{h:02}:{m:02}:{s:02},{ms:03}'
for i,seg in enumerate(segments,1):
    lines=textwrap.wrap(seg,width=37,break_long_words=False,break_on_hyphens=False)
    cues=[lines[k:k+2] for k in range(0,len(lines),2)]
    start=ts
    for c in cues:
        n+=1;dur=max(1.8,len(' '.join(c))/16.5,len(' '.join(c).split())/2.45)
        assert max(map(len,c))<=37 and len(' '.join(c))/dur<=16.51
        out.append(f'{n}\n{tc(ts)} --> {tc(ts+dur)}\n'+ '\n'.join(c));ts+=dur
    meta.append({'scene':i,'start':round(start,3),'end':round(ts,3)})
(P/'SRT_PROVISIONAL.srt').write_text('\n\n'.join(out)+'\n')
(P/'TIMING_PROVISIONAL.json').write_text(json.dumps(meta,indent=2)+'\n')
images=sorted((root/'frames').glob('*.png'))
(P/'FOTOGRAMAS_SHA256.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in images))
for n,chunk in enumerate([images[:4],images[4:]],1):
    out=Image.new('RGB',(len(chunk)*405,720),'#071c29')
    for i,p in enumerate(chunk):out.paste(Image.open(p).resize((405,720)),(i*405,0))
    out.save(root/f'EP041_fotogramas_{n}.png')
print('words',sum(len(s.split()) for s in segments),'cues',len(out) if isinstance(out,list) else len((P/'SRT_PROVISIONAL.srt').read_text().split('\n\n')),'seconds',round(ts,2))
