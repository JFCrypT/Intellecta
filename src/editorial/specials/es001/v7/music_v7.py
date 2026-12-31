import json,pathlib,hashlib,zipfile,subprocess,wave,numpy as np
P=pathlib.Path(__file__).resolve().parent;root=P.parent.parent;rate=48000;dur=json.loads((P/'schedule.json').read_text())['duration'];n=round(dur*rate)
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
with zipfile.ZipFile(root/'Intellecta_CP_index_music_041IG.zip')as z:ledger=json.loads(z.read('production_tools/music_ledger.json'));scan=json.loads(z.read('production_tools/music_rescan_short.json'))
other=root/'Intellecta_Reserva_CC0_otros_8.zip';hol=root/'Intellecta_Reserva_CC0_Holizna_retro_wave.zip'
sources=[(other,'tracks/eyeless-retrowave.wav','MANIFEST_OTHER.json','Eyeless (Retrowave)',95.,54.),(hol,'tracks/07 HoliznaCC0 - Mutant Club.mp3','MANIFEST_HOLIZNA.json','Mutant Club',95.,25.)]
music=np.zeros((0,2),np.float32);info=[];xfade=round(.40*rate)
for k,(archive,entry,manifest,title,start,maxdur)in enumerate(sources):
 if len(music)>=n:break
 remain=n-len(music)+(xfade if k else 0)
 if remain<=0:break
 length=min(round(maxdur*rate),remain);end=start+length/rate
 with zipfile.ZipFile(archive)as z:
  manifest_data=json.loads(z.read(manifest));p=P/'music';p.mkdir(exist_ok=True);f=p/pathlib.Path(entry).name
  if not f.exists():f.write_bytes(z.read(entry))
  rec=next(x for x in manifest_data if x.get('file')==f.name or x.get('title')==title)
 assert sha(f)==rec['sha256'] and 'CC0' in rec['license']
 used=[(x['start_s'],x['end_s'])for x in ledger if x.get('sha256')==rec['sha256']or x.get('title')==title]
 if title=='Eyeless (Retrowave)':used.extend([(55,81.35),(5,35)])
 if title=='Night Life':used.append((110,130))
 assert all(max(start,a)>=min(end,b)for a,b in used)
 r=next(x for x in scan if x['title']==title);pos=[x for x in r['rows']if x['time']>=start-1e-6 and x['time']<end and x['margin']>0]
 curr=start
 for row in pos:
  if row['time']<=curr+1e-6:curr=max(curr,row['time']+10)
 assert curr>=end-1e-6,(title,start,end,curr)
 raw=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-ar',str(rate),'-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
 x=raw[round(start*rate):round(start*rate)+length].copy();assert len(x)==length
 rms=[float(np.sqrt(np.mean(x[i:min(i+rate,len(x))]**2)))for i in range(0,len(x),rate)];assert min(rms)>.01
 x*=.15/np.sqrt(np.mean(x*x))
 if len(music):
  fader=np.linspace(0,1,xfade)[:,None];music=np.concatenate([music[:-xfade],music[-xfade:]*(1-fader)+x[:xfade]*fader,x[xfade:]])
 else:music=x
 info.append({'track':rec,'start_s':start,'end_s':end,'exact_sha256':sha(f),'positive_CLAP_windows':pos,'positive_coverage_end_s':curr,'min_rms':min(rms),'historical_nonoverlap':used})
assert len(music)>=n
music=music[:n];fade=int(.24*rate);music[:fade]*=np.linspace(0,1,fade)[:,None];music[-fade:]*=np.linspace(1,0,fade)[:,None]
with wave.open(str(P/'music_v7.wav'),'wb')as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(rate);w.writeframes((np.clip(music,-1,1)*32767).astype('<i2').tobytes())
q={'status':'PASS: Existing local recording CC0 sources and exact SHA, historical positive CLAP full coverage, non-overlap, no new music generation','duration':dur,'tracks':info,'crossfade_s':.40,'stem_sha256':sha(P/'music_v7.wav'),'caveat':'Historical windows fully cover actual cuts. No claim of fresh CLAP inference or human audition.'}
(P/'QA_MUSIC_V7.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print([(x['track']['title'],x['start_s'],x['end_s'])for x in info])
