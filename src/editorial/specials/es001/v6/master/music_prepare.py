import json,pathlib,hashlib,zipfile,subprocess,wave,re,html
import numpy as np
from scipy.signal import stft
P=pathlib.Path(__file__).resolve().parent;root=P.parent.parent
R=root/'specials_master_runtime/music_other'
name='eyeless-retrowave.wav';src=R/'tracks'/name
rec=next(x for x in json.loads((R/'MANIFEST_OTHER.json').read_text()) if x['file']==name)
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
assert sha(src)==rec['sha256']=="6288dc70d26af0a07900a1fbc721cd1f2146773869990cff19d2351952656cca"
assert 'CC0' in rec['license']
page=R/'more_pages/eyeless-retrowave.html';s=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',page.read_text(errors='ignore'))).split())
assert 'Pretty calm synthwave track' in s and 'Tags: synthwave retrowave' in s and 'CC0' in s
with zipfile.ZipFile(root/'Intellecta_CP_index_music_041IG.zip') as z:ledger=json.loads(z.read('production_tools/music_ledger.json'))
previous=[{'ep':x.get('ep'),'start_s':x['start_s'],'end_s':x['end_s']}for x in ledger if x.get('sha256')==rec['sha256'] or x.get('title')==rec['title']]
previous.append({'ep':'EP085-V3 (reserved)','start_s':55,'end_s':81.35})
rate=48000;n=round((1295/24)*rate);start=95.;end=start+n/rate
assert all(max(start,x['start_s'])>=min(end,x['end_s']) for x in previous)
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(src),'-ar',str(rate),'-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
x=x[round(start*rate):round(start*rate)+n].copy();assert len(x)==n and np.isfinite(x).all()
rms=[float(np.sqrt(np.mean(x[j:min(j+rate,n)]**2))) for j in range(0,n,rate)];assert min(rms)>.014
mono=x.mean(axis=1);f,t,z=stft(mono,fs=rate,nperseg=2048,noverlap=1568)
a=np.abs(z);flux=np.maximum(0,np.diff(a,axis=1)).mean(axis=0)
flux-=flux.mean();corr=np.correlate(flux,flux,'full')[len(flux)-1:];lo,hi=33,100;lag=np.argmax(corr[lo:hi+1])+lo
bpm=6000/lag;beat=float(corr[lag]/max(corr[0],1e-9))
# Existing recorded segment only; no generative synthesis.
fade=int(.25*rate);x[:fade]*=np.linspace(0,1,fade)[:,None];x[-fade:]*=np.linspace(1,0,fade)[:,None]
x*=.15/np.sqrt(np.mean(x*x))
with wave.open(str(P/'music_unmixed.wav'),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(rate);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
qa={'status':'PASS source license and title, exact SHA, new cut non-overlap and active signal; prior contrast on same recording in other cuts','track':{k:rec[k]for k in ['title','author','license','source','sha256','file']},'segment_s':[start,end],'duration_s':n/rate,'sample_rate':rate,'channels':2,'samples':n,'min_rms_1s_before_fade':min(rms),'rms_1s':rms,'observed_flux_period_bpm_candidate':bpm,'normalized_flux_periodicity':beat,'earlier_intervals':previous,'stored_author_description':'Pretty calm synthwave track; author tags synthwave retrowave','historical_CLAP_on_same_source_other_segments':{'EP085-v3 interval_55_81_35':[.5096969604492188,2.133462429046631,.9330739974975586],'EP058-R06 interval_160_192_083':[4.354197025299072,3.9744181632995605,3.6965818405151367,4.101180076599121]},'exact_new_cut_CLAP':'not re-run; no claim of automatic classification of untested cut','stem_sha256':sha(P/'music_unmixed.wav'),'caveat':'Genre based on author’s exact synthwave label and prior same-track positive CLAP; current cut independently checked signal continuity and rhythm. No human audition claim. No external music download.'}
(P/'QA_MUSIC_SOURCE.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2))
print(json.dumps(qa,ensure_ascii=False,indent=2))
