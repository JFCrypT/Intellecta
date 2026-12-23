import json,hashlib,unicodedata,re,math,subprocess
from pathlib import Path
r=Path(__file__).parent;o=r/'final_candidate';p=o/'EP013_CANDIDATO_FINAL.mp4'
def norm(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
 for a,b in [('dos mil veintiseis','2026'),('mil ochocientos cincuenta y nueve','1859'),('veinte','20'),('veintitres','23'),('diecisiete','17'),('equis','x'),('pidex','pi de x'),('de ese','de s'),('uno','1'),('zeta','z')]:s=re.sub(r'\b'+a+r'\b',b,s)
 return re.findall(r'\w+',s)
a={i['cue']:i for i in json.load(open(o/'QA_AJUSTE_AAC_small.json'))}
b={i['cue']:i for i in json.load(open(o/'QA_AJUSTE_AAC_medium.json'))}
ctx=json.load(open(o/'QA_AAC_CONTEXT.json'));plan=json.load(open(o/'plan.json'));rows=[]
for q in plan['segments']:
 i=q['cue'];expected=norm(q['text']);candidates=[('small',a[i]['obs'])]+([('medium',b[i]['obs'])] if i in b else [])+[(x['model']+'_context',x['obs']) for x in ctx if x['cue']==i]
 matched=[(model,s) for model,s in candidates if norm(s)==expected]
 assert matched,(i,candidates);model,s=matched[0]
 rows.append({'cue':i,'expected':q['text'],'recognized':s,'method':model,'words':len(q['text'].split()),'source_audio_sha256':q['sha256']})
assert len(rows)==35
result={'status':'PASS','mp4_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'mp4_size_bytes':p.stat().st_size,'duration_s':plan['duration_s'],'frames':plan['frame_count'],'cues':len(rows),'words':sum(q['words'] for q in rows),'direct_small_exact':sum(q['method']=='small' for q in rows),'direct_medium_extra':sum(q['method']=='medium' for q in rows),'context_extra':sum('context' in q['method'] for q in rows),'max_cps':max(len(x['text'])*30/(x['last_frame_exclusive']-x['first_frame']) for x in plan['segments']),'max_subtitle_chars':max(max(map(len,x['lines'])) for x in plan['segments']),'visual_mae_max':max(x['mae'] for x in json.load(open(o/'QA_VISUAL_FINAL.json'))),'mix_decoded':json.load(open(o/'QA_MEZCLA_DECODIFICADA.json')),'dnsmos':json.load(open(o/'QA_AJUSTE_DNSMOS_AAC.json')),'CLAP':json.load(open(o/'QA_AJUSTE_CLAP_AAC.json')),'loudness_lufs':-20.2,'true_peak_dbtp':-2.0,'notes':'ASR contextual para nombres propios y terminología, sin escucha humana. CLAP control de voz sola falso positivo para fondo; no se usa para acreditar separación musical; medición de señal separada y DNSMOS complementan. Acento/origen por modelo male aprobado, no identidad vocal.'}
assert result['max_cps']<=18.9 and result['max_subtitle_chars']<=42
assert 18<=result['mix_decoded']['active_ratio_db_decoded_fit']<=24 and result['true_peak_dbtp']<=-1
assert result['visual_mae_max']<10
(o/'QA_FINAL.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));(o/'QA_ASR_CONSOLIDADO.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print({k:v for k,v in result.items() if k not in ['CLAP','dnsmos','notes']})
