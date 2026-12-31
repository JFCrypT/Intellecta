from pathlib import Path
import json,hashlib,subprocess,zipfile,numpy as np
base=Path(__file__).resolve().parent;p=base/'music/aerobics-synth-wave.wav';out=base/'output'
h=hashlib.sha256(p.read_bytes()).hexdigest();assert h=='15281c6009faf208c3a5aa0ac80fddc27346528f7d1e5bf2efc5025b29ab591d'
T=json.loads((out/'timeline.json').read_text())['duration_s'];start=10;end=start+T;assert T<=100
with zipfile.ZipFile(base.parents[1]/'Intellecta_CP_music_short_2137.zip')as z:
 cand=next(x for x in json.loads(z.read('production_tools/music_candidates.json')) if x['title']=='Aerobics Synth Wave')
 ledger=json.loads(z.read('production_tools/music_ledger.json'))
 assert cand['sha256']==h;assert not any(x.get('sha256')==h or x.get('title')=='Aerobics Synth Wave' for x in ledger)
 rows=[r for r in cand['rows']if r['time']<end and r['time']+10>start]
 assert rows and all(r['margin']>0 and 'synthwave' in r['top'] for r in rows)
 assert rows[0]['time']<=start and rows[-1]['time']+10>=end and all(b['time']-a['time']<=10 for a,b in zip(rows,rows[1:]))
sr=24000
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(start),'-i',str(p),'-t',str(T),'-ac','1','-ar',str(sr),'-f','f32le','-']),dtype='<f4').astype(float)
m=min(float(np.sqrt(np.mean(x[i:i+sr]**2)))for i in range(0,len(x)-sr,sr));assert m>.08
n=2048;hop=512;chunks=np.lib.stride_tricks.sliding_window_view(x,n)[::hop]*np.hanning(n);power=np.abs(np.fft.rfft(chunks,axis=1))**2;flux=np.maximum(np.diff(np.sqrt(power),axis=0),0).sum(axis=1);flux-=flux.mean()
from scipy.signal import correlate
ac=correlate(flux,flux,mode='full',method='fft')[len(flux)-1:];lo=int(60*sr/(180*hop));hi=int(60*sr/(70*hop));lag=lo+int(np.argmax(ac[lo:hi+1]));bpm=60*sr/(hop*lag)
dest=out/'music_source.wav'
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-i',str(p),'-t',str(T),'-ar','48000','-ac','2','-c:a','pcm_s16le',str(dest)],check=True)
qa={'title':'Aerobics Synth Wave','author':'Pro Sensory','license':'CC0 1.0 Universal public domain dedication','source':'https://opengameart.org/content/aerobics-synth-wave','original_sha256':h,'local_archive':'[archivo privado verificado]','intervals_s':[(start,end)],'crossfade_s':0,'no_overlap_in_verified_ledger':True,'historical_scan_library':'[archivo privado verificado]','historical_CLAP_coverage_entire_interval':True,'specific_historical_CLAP_windows':rows,'min_margin':min(r['margin']for r in rows),'min_1s_rms':m,'beat_autocorrelation_bpm':bpm,'cut_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'qualification':'Original authorized local CC0 recording; exact selected interval covered by positive prior CLAP windows. Newly computed segment energy and beat diagnostic, not human audition.'}
(out/'QA_music.json').write_text(json.dumps(qa,indent=2));print(json.dumps(qa,indent=2))
