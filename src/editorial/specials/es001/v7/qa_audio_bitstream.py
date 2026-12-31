import subprocess,json,hashlib,pathlib,numpy as np
P=pathlib.Path('.');a=P/'preflight_r2.m4a';b=P/'ES001_V7_MASTER_NARRATIVO.mp4'
def packets(p):
 x=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_packets','-show_data_hash','sha256','-show_entries','packet=data_hash,pts_time,duration_time','-of','json',str(p)]))['packets'];return x
x,y=packets(a),packets(b);hx=[z['data_hash']for z in x];hy=[z['data_hash']for z in y]
def pcm(p):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','2','-ar','48000','-f','f32le','-']),'<f4').copy().reshape(-1,2)
u,v=pcm(a),pcm(b);n=min(len(u),len(v));assert np.array_equal(u[:n],v[:n]);assert hx[:len(hy)]==hy if len(hx)>=len(hy)else hy[:len(hx)]==hx
diff=abs(len(u)-len(v));assert diff<4800
q={'status':'PASS AAC payload exact from validated preflight','preflight_packets':len(x),'master_packets':len(y),'exact_packet_hash_sequence':hx==hy,'preflight_decoded_samples':len(u),'master_decoded_samples':len(v),'exact_PCM_common_prefix':True,'extra_terminal_padding_samples':diff,'preflight_audio_packet_sha256':hashlib.sha256(''.join(hx).encode()).hexdigest(),'master_audio_packet_sha256':hashlib.sha256(''.join(hy).encode()).hexdigest()}
(P/'QA_AUDIO_BITSTREAM.json').write_text(json.dumps(q,indent=2));print(q)
