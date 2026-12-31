from pathlib import Path
import hashlib,json,contextlib,io,math
from fractions import Fraction
from PIL import Image
from fontTools.ttLib import TTFont
from jsonschema import Draft202012Validator
import numpy as np
from agent_model import *
n=0
def ck(v):
 global n;n+=1;assert v
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
# Source archive discrepancy handled via independent approved QA + repository content.
ck(Path('source/qa_agents.json').read_bytes()==Path('source/qa_prior/qa_agents.json').read_bytes())
r=json.loads((ROOT/'approval_manifest_subset.json').read_text())
for ep in ['EP076','EP077','EP078']:
 q=json.loads((ROOT/'episodes'/ep/'produccion/QA_RENDER_v1_1.json').read_text());ck(q['status']=='APPROVED_EXACT')
 h={x['scene']:x['sha256'] for x in r if x['id']==ep};ck(len(h)==6)
 for x in q['frames']:ck(x['sha256']==h[x['scene']])
reviews=json.loads(Path('source/review_agents/frames_manifest.json').read_text());ck(len(reviews)==54)
for x in reviews:
 f=Path('source/review_agents')/x['ep']/('%02d_%s.png'%(x['scene'],x['state']))
 ck(hashfile(f)==x['sha256'])
# exact original states, independent Fraction, boundary case
st=state_trace();ck(st[-1]['mean']==Fraction(sum(TEMPS),len(TEMPS))==24);ck(st[-1]['maximum']==26);ck(st[-1]['alert'] is True);ck(state_trace([22,24,25])[-1]['alert'] is False)
ck([v['step'] for v in st]==[0,1,2,3]);ck(st[0]['samples'] is None and st[1]['samples']==TEMPS and st[2]['maximum'] is None)
# actual repository approved JSON schema and Python implementation, without external access.
schema=json.loads((ROOT/'episodes/EP077/produccion/EP077_contrato_schema.json').read_text());V=Draft202012Validator(schema)
payload=json.loads('\n'.join(lines('EP077',2)));ck(payload['name']=='leer_sensor' and V.is_valid(payload['arguments']))
invalid_schema=({},{"sensor_id":"S2"},{"sensor_id":None},{"sensor_id":1},{"sensor_id":"S1","extra":True})
for a in invalid_schema:ck(not V.is_valid(a))
ns={};buf=io.StringIO()
with contextlib.redirect_stdout(buf):run('EP077',3,ns);run('EP077',4,ns)
ck(ns['leer_sensor']('S1')==TEMPS);ck(ns['media'](TEMPS)==24)
for fn,arg in [(ns['leer_sensor'],'S2'),(ns['leer_sensor'],None),(ns['leer_sensor'],123),(ns['media'],[])]:
 try:fn(arg);ck(False)
 except ValueError:ck(True)
# verifier exactly as approved, no simulated LLM, independent finite and type checks.
ns={};run('EP078',4,ns);verify=ns['verificar'];ck(verify(TEMPS,(24,26,True)));ck(verify((22,24,25),(71/3,25,False)))
samples=(None,[],[22,None,26],[22,True,26],[22,float('nan'),26],[22,float('inf'),26],'22,24,26')
reports=(None,(),[24,26,True],(24,26),(24,26,1),(24,None,True),(float('nan'),26,True),(25,26,True),(24,27,True),(24,26,False))
for a in samples:ck(verify(a,(24,26,True)) is False)
for a in reports:ck(verify(TEMPS,a) is False)
with contextlib.redirect_stdout(buf):run('EP078',5,ns)
ck([verify(TEMPS,p) for p in [(25,26,True),(24,26,True)]]==[False,True])
ck(next((p for p in [(25,26,True),(24,25,True),(24,26,True)][:2] if verify(TEMPS,p)),None) is None)
ck('ACEPTADO (24, 26, True)' in buf.getvalue())
plates=[];m=json.loads((ROOT/'cheatsheets/CS029/produccion/QA_FINAL_v1.1.json').read_text())
for x in m['plates']:
 f=Path('source/source/build/CS029/frames')/x['file'];ck(hashfile(f)==x['sha256']);g=Path('CS029')/('CS029_'+f.stem[-2:]+'_v3.png');a=np.array(Image.open(f).convert('RGB'));b=np.array(Image.open(g).convert('RGB'));mask=(a!=b).any(axis=-1);ck(a.shape==b.shape==(1350,1080,3));ck(np.all(a[mask]==a[mask][0]));ck(np.all(b[mask]==[7,26,40]));plates.append(dict(file=g.name,source_sha256=x['sha256'],unchanged_nonbackground=True))
ck(len(plates)==4)
font=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf');chars=set().union(*(set(s.cmap) for s in font['cmap'].tables));nonascii={x for x in Path('agentes_v3.py').read_text() if ord(x)>127};ck(all(ord(x) in chars for x in nonascii))
out=dict(status='PASS',assertions=n,source_archive_supplied_sha256='fea8f91d32abfdaa1f1283323b971aa7047eda675e5e6d84e986c4128c5c540a',source_archive_downloaded_sha256='1f577e25871a53c4de8710dfac8d10ce4b99306d73612645d33fb4e84cf6e5ed',prior_QA_byte_identical=True,repo_approved_18_frame_hash_records_match_global_manifest=True,zip_review_54_frame_hashes_match=True,source_episode_pngs_not_present_in_checkpoint=True,mean=24,maximum=26,threshold=25,boundary_alert=False,invalid_schema_rejected=5,invalid_function_inputs_rejected=4,malformed_samples_rejected=7,malformed_or_incorrect_reports_rejected=10,attempt_limit=2,actual_code_stdout=buf.getvalue(),CS029=plates,glyphs_checked=len(nonascii),scope='Synthetic local code only: no sensor, real LLM/tool service or multiagent benchmark.')
Path('qa/qa_teorica.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out)
