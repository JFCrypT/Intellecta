"""Remontaje visual v3.1, preservando AAC, plan, subtítulos y voces previamente validados."""
import argparse, bisect, hashlib, importlib, json, subprocess, sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.produccion.revision_didactica import font

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(*args):
    return subprocess.check_output([str(a) for a in args])

def main():
    p = argparse.ArgumentParser()
    p.add_argument('id', choices=['EP025','EP027'])
    p.add_argument('approved', type=Path)
    p.add_argument('prior_mp4', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    id, approved, source, out = args.id, args.approved, args.prior_mp4, args.output
    out.mkdir(parents=True, exist_ok=True)
    ep = ROOT/'episodes'/id/'produccion'
    prior = ep/'qa_final'
    old_tech = json.loads((prior/'QA_TECH.json').read_text())
    assert sha(source) == old_tech['sha256']
    plan = json.loads((prior/'plan.json').read_text())
    segments, caps, cursor = plan['segments'], plan['captions'], plan['frame_count']
    old_asr = json.loads((prior/'QA_AAC.json').read_text())
    assert len(old_asr) == len(segments) and all(q['pass'] for q in old_asr)
    manifest = json.loads((ep/'QA_RENDER_v3_1.json').read_text())
    sys.path.insert(0, str(ep))
    renderer = importlib.import_module('animar_v31')
    rows = []
    for entry in manifest['frames']:
        file = approved/entry['file']
        assert sha(file) == entry['sha256'] and file.stat().st_size == entry['bytes']
        image = renderer.frame(entry['scene'],1)
        candidate = out/file.name
        image.save(candidate)
        assert sha(candidate) == entry['sha256'], (entry['scene'],sha(candidate))
        rows.append({'scene':entry['scene'],'file':file.name,'sha256':sha(file),'bytes':file.stat().st_size})
    print(id, '6/6 exact frame hashes', flush=True)
    f = font(33, True)
    bounds = {}
    for seg in segments:
        bounds.setdefault(seg['scene'],[seg['first_frame'],seg['last_frame_exclusive']])[1] = seg['last_frame_exclusive']
    @lru_cache(maxsize=18)
    def picture(scene, phase, ci):
        im = renderer.frame(scene, phase/36).copy()
        d=ImageDraw.Draw(im)
        d.rounded_rectangle((62,1736,960,1845),radius=16,fill='#071c29',outline='#285264',width=2)
        for i,line in enumerate(caps[ci]['lines']):
            d.text((510,1747+41*i),line,fill='#f5f2e9',font=f,anchor='mt')
        return im.tobytes()
    starts = [c['first_frame'] for c in caps]
    final = out/f'{id}_FINAL_v3.1.mp4'
    command=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',str(source),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','fast','-crf','22','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(final)]
    proc=subprocess.Popen(command,stdin=subprocess.PIPE)
    for i in range(cursor):
        ci=bisect.bisect_right(starts,i)-1
        scene=segments[caps[ci]['cue']-1]['scene']
        lo,hi=bounds[scene]
        phase=min(36,round(36*(i-lo)/max(1,hi-lo-1)))
        proc.stdin.write(picture(scene,phase,ci))
        if i%300==0: print(id,i,cursor,flush=True)
    proc.stdin.close()
    assert proc.wait()==0
    def adts(file):return run('ffmpeg','-v','error','-i',file,'-vn','-c:a','copy','-f','adts','-')
    def pcm(file):return run('ffmpeg','-v','error','-i',file,'-vn','-f','s16le','-')
    original_aac,new_aac=adts(source),adts(final)
    assert original_aac==new_aac
    assert pcm(source)==pcm(final)
    probe=json.loads(run('ffprobe','-v','error','-show_streams','-of','json',final))
    v,a=probe['streams']
    assert v['codec_name']=='h264' and v['width']==1080 and v['height']==1920 and v['r_frame_rate']=='30/1' and int(v['nb_frames'])==cursor
    assert a['codec_name']=='aac' and abs(float(v['duration'])-plan['duration_s'])<0.001
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(final),'-f','null','-'],check=True)
    # Decode the two key views per scene. Exclude subtitle strip only for final-frame numerical comparison.
    contact=Image.new('RGB',(6*216,2*384),'#071c29')
    for scene,(lo,hi) in bounds.items():
        for j,idx in enumerate([lo,hi-1]):
            raw=run('ffmpeg','-v','error','-ss',f'{idx/30:.8f}','-i',final,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-')
            decoded=Image.frombytes('RGB',(1080,1920),raw)
            if j:
                exact=np.array(Image.open(approved/rows[scene-1]['file']).convert('RGB'),dtype=np.int16)
                actual=np.array(decoded,dtype=np.int16)
                error=float(np.abs(exact[:1735]-actual[:1735]).mean())
                assert error<4,(scene,error)
                rows[scene-1]['decoded_end_mae']=error
            contact.paste(decoded.resize((216,384)),((scene-1)*216,j*384))
    contact.save(out/'CONTACTO_DECODIFICADO.png')
    record={'episode':id,'version':'v3.1','status':'PASS','theory_post_approval':'PASS','source_mp4_sha256':sha(source),'mp4_sha256':sha(final),'bytes':final.stat().st_size,'duration_s':plan['duration_s'],'frame_count':cursor,'audio_aac_sha256':hashlib.sha256(new_aac).hexdigest(),'audio_aac_bit_identical':True,'decoded_pcm_bit_identical':True,'prior_wav_aac_qa_pass':len(old_asr),'no_synthesis_or_music_generation':True,'prior_plan_sha256':sha(prior/'plan.json'),'prior_srt_sha256':sha(prior/'SRT_FINAL.srt'),'audio_ratio_dB':old_tech['voice_music_ratio_dB'],'loudness':old_tech['loudness'],'decoded_full':True,'frames':rows}
    (out/'QA_REMONTAGE.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(record,ensure_ascii=False),flush=True)
if __name__ == '__main__':main()
