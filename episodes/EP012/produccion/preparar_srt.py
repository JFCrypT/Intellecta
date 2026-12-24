"""Subtítulos editoriales provisionales. Ajustar a narración real tras aprobación."""
from pathlib import Path
import re, textwrap, json, math
BASE=Path(__file__).resolve().parent
s=next(p for p in (BASE/'guion.md',BASE/'GUION.md') if p.is_file()).read_text()
s=s.split('## Narración',1)[1].split('## Storyboard',1)[0]
scenes=re.findall(r'^(\d+)\. (.+)$',s,re.M)
assert len(scenes)==7
cues=[];t=0
for scene,body in scenes:
    # Partition words; two mobile-safe lines per cue.
    words=body.split();i=0
    while i<len(words):
        j=i+1
        while j<len(words) and len(textwrap.wrap(' '.join(words[i:j+1]),width=38,break_long_words=False,break_on_hyphens=False))<=2 and len(' '.join(words[i:j+1]))<=71:j+=1
        chunk=' '.join(words[i:j]);lines=textwrap.wrap(chunk,width=38,break_long_words=False,break_on_hyphens=False)
        assert len(lines)<=2 and max(map(len,lines))<=38
        dur=max(1.7,len(chunk)/16)
        ms=math.ceil(dur*1000)
        cues.append(dict(scene=int(scene),start_ms=t,end_ms=t+ms,text=chunk,lines=lines));t+=ms;i=j
def fmt(ms):h,rest=divmod(ms,3600000);m,rest=divmod(rest,60000);s,x=divmod(rest,1000);return f'{h:02}:{m:02}:{s:02},{x:03}'
(BASE/'SRT_PROVISIONAL.srt').write_text('\n\n'.join(f"{i+1}\n{fmt(c['start_ms'])} --> {fmt(c['end_ms'])}\n"+'\n'.join(c['lines']) for i,c in enumerate(cues))+'\n')
(BASE/'cues_provisionales.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2)+'\n')
assert ' '.join(v['text'] for v in cues)==' '.join(b for _,b in scenes)
assert all(c['end_ms']>c['start_ms'] for c in cues)
print(len(cues), 'cues', 'provisional seconds',t/1000,'max cps',max(len(c['text'])/((c['end_ms']-c['start_ms'])/1000) for c in cues))
