#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
import numpy as np
import math,json

def need(ok,tag):
    if not ok: raise RuntimeError(tag)

def get_b(N):
    # Genuine periodized Gaussian coherent seed and exact finite ambiguity function.
    x=np.arange(N)/N
    g=sum(np.exp(-np.pi*N*(x+j)**2) for j in range(-4,5)); g/=np.linalg.norm(g)
    jj=np.arange(N); shifts=(jj[:,None]+jj[None,:])%N
    amb=np.abs(np.fft.fft(g[None,:]*g[shifts],axis=1))**2 # rows l, columns u
    need(abs(amb.sum()-N)<1e-8*N,('tight frame',N))
    # Exact finite Weyl-diagonal contact symbol via circular convolution.
    B=np.fft.ifft2(np.fft.fft2(amb)**2).real/N
    need(B.min()>-1e-11 and B.max()<.999,('positive subunit contact',N))
    need(abs(B.sum()-N)<1e-8*N,('contact trace',N))
    return np.maximum(B,0)

def cycle_stats(N,B):
    u,l=np.indices((N,N)); # array indexed (l,u), use properly separated
    ll,uu=np.indices((N,N)); target=((4*uu+3*ll)%N)*N+(3*uu+2*ll)%N
    target=target.ravel(); ell=-np.log1p(-B.ravel()); seen=np.zeros(N*N,dtype=np.bool_)
    det=ell.sum(); sq=0.; short=[0.]*5; cycles=0
    for k in range(N*N):
        if seen[k]:continue
        t,klen,a=k,0,0.
        while not seen[t]:
            seen[t]=True;klen+=1;a+=ell[t];t=int(target[t])
        need(t==k,('cycle perm',N,k))
        cycles+=1;sq+=a*a/klen
        for m in range(1,6):
            if m%klen==0:short[m-1]+=a
    need(seen.all(),('all residues',N))
    # Finite-time singular-log squares of weighted permutation power, and majorization.
    ellmat=ell.copy();step=np.arange(N*N); corridors=[]
    for m in range(1,9):
        if m>1:step=target[step];ellmat+=ell[step]
        v=np.dot(ellmat,ellmat)
        need(m*m*sq<=v+1e-8*max(1,v),('majorization',N,m))
        corridors.append(float(v/N))
    return {'N':N,'cycles':cycles,'trace_B_over_N':float(B.sum()/N),'max_B':float(B.max()),'det_loss_over_N':float(det/N),'eigenlog_square_over_N':float(sq/N),'short_angular_log_mass_upper_over_N':[v/N for v in short],'singular_log_square_over_N_m1_to8':corridors}
out={'scope':'Finite exact bare weighted permutation algebra + floating periodized Gaussian ambiguity/FFT; NOT actual nonzero-kick fixed-strength asymptotic.', 'target_radial_loss':2*sum(2**(-k)/k**2 for k in range(1,80)), 'rows':[]}
for N in (9,41,81,123,1681):
    B=get_b(N);out['rows'].append(cycle_stats(N,B));print('N',N,'loss',out['rows'][-1]['det_loss_over_N'],'square',out['rows'][-1]['eigenlog_square_over_N'],flush=True)
print(json.dumps(out,sort_keys=True))
