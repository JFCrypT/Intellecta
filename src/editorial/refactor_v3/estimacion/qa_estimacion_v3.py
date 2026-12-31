from pathlib import Path
import json,hashlib,zipfile,math,subprocess,ast
from PIL import Image
import numpy as np
from models import *
here=Path(__file__).resolve().parent;src=here.parent/'source';zp=here.parent/'Estimacion_Algoritmos_Manim_v2.0_checkpoint.zip'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
zip_sha='6e70cd23db43a09e55c169a6bd54994e1412e19abb62176a37b081981a97ed42'
assert sha(zp)==zip_sha
old=json.loads((src/'qa_estimation.json').read_text())
with zipfile.ZipFile(zp) as zf:
 assert zf.testzip() is None
 source_cs={}
 for p in sorted((src/'original_sources/flat').glob('CS011_*.png')):
  member='original_sources/flat/'+p.name
  assert zf.read(member)==p.read_bytes()
  source_cs[p.name]=sha(p)
 assert len(source_cs)==4
# Reproduce old data from independently written seed expression, then use information-form update.
measure=5+np.random.default_rng(21).normal(0,.6,61)
assert np.array_equal(measure,Z)
assert len(Z)==len(X)==len(P)==len(K)==61
assert Z.min()>3.5 and Z.max()<6.5 and X.min()>3.5 and X.max()<6.5
state=3.;cov=1.;xx=[];pp=[];gg=[]
for z in measure:
 prior=cov+.01
 # Information form, independently equivalent to classical correction.
 cov=1/(1/prior+1/.36)
 state=cov*(state/prior+z/.36)
 xx.append(state);pp.append(cov);gg.append(cov/.36)
assert np.allclose(xx,X,rtol=0,atol=1e-13)
assert np.allclose(pp,P,rtol=0,atol=1e-13)
assert np.allclose(gg,K,rtol=0,atol=1e-13)
assert np.allclose(PRIOR[:,1],np.r_[P0,P[:-1]]+Q,rtol=0,atol=1e-14)
assert np.allclose(INNOV,Z-np.r_[X0,X[:-1]],rtol=0,atol=1e-14)
assert np.allclose([Z[0],X[0],K[0],P[0]],[old['EP004'][x] for x in ['z_first','state_first','gain_first','cov_first']],rtol=0,atol=1e-13)
assert np.isclose(RMSE_Z,old['EP004']['rmse_sensor'],atol=1e-13)
assert np.isclose(RMSE_X,old['EP004']['rmse_filter'],atol=1e-13)
assert np.isclose(PINF,old['EP004']['P_steady'],atol=1e-13)
assert abs(P[-1]-PINF)<1e-8 and abs((PINF+Q)*R/(PINF+Q+R)-PINF)<1e-13
# Nyquist and phase-zero exact example: sin(2π*15*k/12)=sin(2π*3*k/12+2πk).
alias_err=float(np.max(np.abs(np.sin(2*np.pi*15*TS)-SAMPLES)))
assert alias_err<1e-13 and FS/2==6 and fold(15)==3 and FS/F1==4
fold_points=np.arange(0,37,6);assert [fold(x)for x in fold_points]==[0,6,0,6,0,6,0]
# Independent nearest-multiple folded-frequency calculation.
for f in np.linspace(0,36,721):assert abs(fold(f)-min(abs(f-i*FS)for i in range(-4,6)))<1e-12
# RC transfer H from impedance divider with C selected for Fc=4 and R_load omitted.
R_rc=1000.;C_rc=1/(2*math.pi*R_rc*FC)
for f in [.1,1,4,15,36]:
 Zc=1/(1j*2*math.pi*f*C_rc);H=Zc/(R_rc+Zc)
 assert abs(H-rc(f))<1e-12
assert np.isclose(abs(rc(FC)),1/math.sqrt(2)) and np.isclose(np.angle(rc(FC),deg=True),-45)
assert round(abs(rc(15)),3)==.258
# Binary search, independent oracle, exact history and worst-case bound.
assert RESULT==14 and HISTORY==[tuple(t)for t in old['EP006']['history']]
n=0
for length in range(1,130):
 arr=list(range(0,2*length,2))
 for t in range(-1,2*length+1):
  idx,h=search(arr,t);expected=arr.index(t) if t in arr else None
  assert idx==expected and len(h)<=length.bit_length()
  for l,r,m in h:assert l<=m<=r and m==l+(r-l)//2
  n+=1
assert n==17028
assert [a.bit_length() for a in [16,1024,1000000]]==[5,11,20]
# Digital waveform checks.
assert UART_BITS==[1,0,1,0,0,1,0,1] and UART_FRAME==[0,1,0,1,0,0,1,0,1,1]
assert sum(b<<i for i,b in enumerate(UART_BITS))==UART_DATA and 9600/len(UART_FRAME)==960
# SPI actual timing constants extracted from visual script, not separate assumed values.
tree=ast.parse((here/'cs011.py').read_text())
timing={}
for item in tree.body:
 if isinstance(item,ast.Assign):
  for k in item.targets:
   if isinstance(k,ast.Name) and k.id in {'xstart','rise','fall','cs','mosi'}:
    try:timing[k.id]=ast.literal_eval(item.value)
    except ValueError:
     if k.id=='cs':timing[k.id]=eval(compile(ast.Expression(item.value),'<CS timing>','eval'),{'__builtins__':{}},{'xstart':timing['xstart']})
assert timing['xstart']==242 and timing['rise']==[321,474,627,780] and timing['fall']==[397,550,703,856]
assert all(timing['xstart']<a<b for a,b in zip(timing['rise'],timing['fall']))
assert all(timing['fall'][i]<timing['rise'][i+1] for i in range(3))
cs=timing['cs'];assert cs[2]==(242,907) and cs[-3]==(898,907) and cs[-2]==(898,865)
assert timing['fall'][-1]<cs[-2][0]
# For this mode-0 diagram, first bit is stable before rising and next changes on preceding falling.
changes=[(timing['xstart'],SPI_BITS[0])]+list(zip(timing['fall'][:-1],SPI_BITS[1:]))
assert [next(b for x,b in reversed(changes) if x<=a) for a in timing['rise']]==SPI_BITS
assert CAN_IDS==[0x120,0x128] and CAN_DIFF==7 and 10-CAN_DIFF==3
assert CAN_BITS[0][CAN_DIFF]==0 and CAN_BITS[1][CAN_DIFF]==1
assert list(map(int,old['CS011']['uart_bits']))==UART_BITS
assert CAN_DIFF==old['CS011']['CAN_first_diff_index_MSB']
assert min(CAN_IDS)==0x120
sources=[
 {'ref':'Checkpoint autorizado exacto','library_id':'libfile_ab007d0db7bc8191809187e8f72bb2ad','sha256_zip':zip_sha,
  'note':'ZIP completo idéntico y 4 PNG extraídos cotejados byte a byte con miembros ZIP. No incluye manifest de aprobación externo; QA histórico informa v1.1 exacto. Se preserva contenido de los cuatro diagramas, nueva composición.', 'cs011_source_sha256':source_cs},
 {'ref':'Welch & Bishop, An Introduction to the Kalman Filter','url':'https://www.cs.unc.edu/~welch/media/pdf/kalman_intro.pdf'},
 {'ref':'MIT 6.003 Signals and Systems, Lecture 21 Sampling','url':'https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-21-sampling/'},
 {'ref':'MIT 6-101 Low-pass RC filter','url':'https://ocw.mit.edu/courses/6-101-introductory-analog-electronics-laboratory-spring-2007/974637ab09f4d067eecbf603434c49b0_lpass_filter.pdf'},
 {'ref':'Princeton, Sedgewick & Wayne, Algorithms 4e BinarySearch','url':'https://algs4.cs.princeton.edu/code/edu/princeton/cs/algs4/BinarySearch.java.html'},
 {'ref':'Microchip EUSART/AUSART UART 8N1','url':'https://developerhelp.microchip.com/xwiki/bin/view/products/mcu-mpu/8-bit-pic/peripherals/eusart-ausart/'},
 {'ref':'Microchip SPI Introduction','url':'https://developerhelp.microchip.com/xwiki/bin/view/applications/SPI/'},
 {'ref':'NXP UM10204 I2C-bus specification','url':'https://www.nxp.com/docs/en/user-guide/UM10204.pdf'},
 {'ref':'CiA CAN CC arbitration','url':'https://can-cia.org/can-knowledge/can-cc'},
 {'ref':'CiA high-speed CAN transmission','url':'https://www.can-cia.org/can-knowledge/can-hs-transmission'}]
checks={'EP004':{'seed':SEED,'samples':N,'61 estimates and covariances independent information form':'PASS','gain_first':float(K[0]),'z_first':float(Z[0]),'state_first':float(X[0]),'cov_first':float(P[0]),'rmse_sensor':RMSE_Z,'rmse_filter':RMSE_X,'P_steady':PINF,'scope':'Synthetic constant truth=5 m; filtered with random-walk model Q=.01; no hardware.'},
 'EP005':{'fs_hz':FS,'Nyquist_hz':FS/2,'13_samples_alias_max_abs_error':alias_err,'alias_15_hz':fold(15),'fold_grid_721':'PASS','RC_f_c_hz':FC,'RC_gain':abs(rc(FC)),'phase_deg':float(np.angle(rc(FC),deg=True)),'RC_gain_15_hz':abs(rc(15)),'scope':'phase-zero sines; ideal sampling vs nonideal real RC response; impedance divider check.'},
 'EP006':{'index':RESULT,'history':HISTORY,'exhaustive_cases':n,'worstcase_inspections':[5,11,20]},
 'CS011':{'UART':{'LSB_data':UART_BITS,'frame':UART_FRAME,'rate_bytes_per_second':960},'SPI':{'sampled_bits':SPI_BITS,'rises':timing['rise'],'falls':timing['fall'],'CS_release':898,'CPOL':0,'CPHA':0,'last_fall_before_CS_release':'PASS'},
 'I2C':{'source_topology':'SDA/SCL, pull-up each to VDD; 3 devices; SENSOR0x48,EEPROM0x50; no bridge at crossing without dot; ground omitted per diagram. Framing START, 7-bit address,W=0,ACK,data+ACK,STOP; SDA stable high SCL except START/STOP. Visual check, not hardware test.'},
 'CAN':{'IDs':[hex(s)for s in CAN_IDS],'bits':CAN_BITS,'first_diff_index_MSB':CAN_DIFF,'bit':3,'winner':'0x120','termination':'120Ω each of two physical ends of high-speed pair; 3 transceiver nodes; no hardware test'}}}
files={}
for p in sorted((here/'videos').glob('*.mp4')):
 meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames','-show_entries','format=duration,size','-of','json',str(p)]))
 assert len(meta['streams'])==1 and meta['streams'][0]['codec_type']=='video'
 assert (meta['streams'][0]['width'],meta['streams'][0]['height'],meta['streams'][0]['avg_frame_rate'])==(540,960,'24/1')
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
 files[str(p.relative_to(here))]={'sha256':sha(p),'bytes':p.stat().st_size,'probe':meta,'decode':'PASS'}
for p in sorted((here/'CS011').glob('*.png')):
 with Image.open(p) as im:im.verify()
 with Image.open(p) as im:assert im.size==(1080,1350)
 files[str(p.relative_to(here))]={'sha256':sha(p),'bytes':p.stat().st_size,'size':[1080,1350],'decode':'PASS'}
assert len(files)==7
for name in ['models.py','estimacion_v3.py','cs011.py','qa_estimacion_v3.py']:
 p=here/name;files[name]={'sha256':sha(p),'bytes':p.stat().st_size}
report={'estado':'PASS teoría, fidelidad checkpoint, ejemplos numéricos y decodificación; no prueba de hardware y no garantía universal.','version':'Estimacion v3.0','fuentes':sources,'checks':checks,'files':files}
(here/'qa'/'QA_Estimacion_v3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(checks,ensure_ascii=False,indent=2))
