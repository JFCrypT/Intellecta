import numpy as np, math, json
from scipy.special import ndtr,erfc
from pathlib import Path
from simulation import constellation,simulate,SEED,N
out={}
expected=json.loads((Path(__file__).parent/'mc_ber_original.json').read_text())
actual,samp=simulate(True)
assert actual==expected
out['monte_carlo_exact']=True;out['seed']=SEED;out['symbols_each_scheme_db']=N
out['rows']=actual
q=lambda x: .5*erfc(x/np.sqrt(2))
def exact_independent(k,db):
    # 1D Gaussian decision intervals with Gray Hamming distance
    c,labels=constellation(k)
    lev=np.unique(c.real); n=len(lev); b=k//2
    gray=labels[:n,:b]
    sig=np.sqrt(1/(k*10**(db/10))/2)
    edges=np.r_[-np.inf,(lev[:-1]+lev[1:])/2,np.inf]
    probs=ndtr((edges[1:][None,:]-lev[:,None])/sig)-ndtr((edges[:-1][None,:]-lev[:,None])/sig)
    ham=np.count_nonzero(gray[:,None,:]!=gray[None,:,:],axis=2)
    return (probs*ham).sum()/(n*b)
checks=[]
for k in [2,4]:
    c,l=constellation(k); d=np.abs(c[:,None]-c[None,:]);np.fill_diagonal(d,np.inf)
    assert abs(np.mean(abs(c)**2)-1)<1e-15
    assert abs(d.min()-(np.sqrt(2) if k==2 else 2/np.sqrt(10)))<1e-15
    h=np.count_nonzero(l[:,None,:]!=l[None,:,:],axis=2)
    assert np.all(h[np.isclose(d,d.min())]==1)
    for row in [r for r in actual if r['k']==k]:
        gamma=10**(row['db']/10);u=np.sqrt(.8*gamma)
        formula=q(np.sqrt(2*gamma)) if k==2 else (3*q(u)+2*q(3*u)-q(5*u))/4
        ref=exact_independent(k,row['db'])
        assert abs(formula-ref)<1e-14
        sigma=np.sqrt(ref*(1-ref)/row['bits'])
        # standardized dev approx for diagnostics, bits within a symbol not all iid in 16-QAM
        z=(row['ber']-ref)/sigma
        assert abs(z)<5
        checks.append(dict(k=k,db=row['db'],theory=float(formula),independent=float(ref),monte_carlo=float(row['ber']),z_approx=float(z)))
out['closed_form_independent_gaussian_partition_checks']=checks
u=np.linspace(0,1,1001)
for bit in [0,1]:
    assert np.allclose(np.cos(2*np.pi*4*u+np.pi*bit),(-1)**bit*np.cos(2*np.pi*4*u))
    # independent zero crossings exclude endpoints; exact time interval 1ms
    for f in [2,4]:
        y=np.cos(2*np.pi*f*u)
        assert np.count_nonzero(np.signbit(y[:-1])!=np.signbit(y[1:]))==2*f
    assert abs(bit*np.cos(2*np.pi*4*u)).max()==bit
assert 25/10000==.0025
assert np.isclose(1e6*np.log2(4),2e6) and np.isclose(1e6*np.log2(16),4e6)
out['EP097_waveforms']='1011, 4 kHz ASK OOK 1/0 and BPSK 0/pi; FSK 2/4 kHz; Ts=1 ms; 2×f zero crossings.'
out['EP098']='I/Q Gray nearest-neighbor Hamming 1, Es=1 and dmin sqrt2 vs 2/sqrt10; rate test 1 Mbaud.'
out['EP099_sample_checks']={}
for k,(c,l,idx,s,r,j,n0) in samp.items():
    assert np.all(abs(r.real)<=1.6) and np.all(abs(r.imag)<=1.6)
    dec=np.argmin(abs(r[:,None]-c)**2,axis=1); assert np.all(j==dec)
    out['EP099_sample_checks'][str(k)]={'first_128_symbols':len(idx),'actual_symbol_errors':int(np.count_nonzero(idx!=j)),'N0':n0,'axis_sigma':math.sqrt(n0/2)}
out['sources']=[
'https://ocw.mit.edu/courses/6-02-introduction-to-eecs-ii-digital-communication-systems-fall-2012/6fb1d88aaf5f8d2e9e7655158d1c4408_MIT6_02F12_chap10.pdf',
'https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html',
'https://www.mathworks.com/help/comm/ug/mathematical-expressions-and-notations-used-in-ber-analysis.html',
'https://www.mathworks.com/help/comm/ug/examine-16-qam-using-matlab.html','https://www.mathworks.com/help/comm/ref/bpskmodulatorbaseband.html']
out['status']='PASS'
Path('qa_numeric.json').write_text(json.dumps(out,indent=2))
print('PASS 10/10 seeded BER reproduced; theoretical 10/10 exact independent CDF partitions, max abs error',max(abs(x['theory']-x['independent']) for x in checks))
