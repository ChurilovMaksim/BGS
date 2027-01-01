#!/usr/bin/env python3
"""Finite arithmetic, Fourier multiplier and extra-blur contraction controls; no native asymptotic threshold."""
if not __debug__: raise SystemExit('Refuse optimized run')
import itertools,json,math
import numpy as np
rng=np.random.default_rng(20270101)

N=41; m=401; p=3;G=math.ceil(10*math.log2(N));dates=[i*(G+2) for i in range(2*p)]
# choose a larger cycle if needed to fit the short arc
m=max(m,3*(dates[-1]+1)+1)
seen=set(); max_mult_err=0.
for pattern in itertools.product((0,1,-1),repeat=p):
    if not any(pattern):continue
    s=np.zeros(m,dtype=int)
    for i,sgn in enumerate(pattern):s[dates[2*i]]=sgn;s[dates[2*i+1]]=-sgn
    d=4*s; r=6*d-np.roll(d,1)-np.roll(d,-1);q=r//4
    assert set(r)<=set((0,4,-4,24,-24));assert r.sum()==0 and np.all(r%4==0)
    k=np.count_nonzero(s);assert np.sum(q.astype(np.int64)**2)==38*k
    key=tuple(r%N);assert key not in seen;seen.add(key)
    assert all(not np.array_equal(np.roll(r,j)%N,r%N) for j in range(1,m))
    for L in (10,N*N,10*N*N,int(N*N*math.log(N)*.001)):
        logmult=2*L*np.log(np.cos(np.pi*q/N)).sum()
        # N=41 not in eventual 400 constant bound; use exact finite profile
        X=-2*N*N*(2*np.log(np.cos(np.pi/N))+np.log(np.cos(6*np.pi/N)))
        max_mult_err=max(max_mult_err,float(abs(logmult+X*L*k/N**2)))
        assert abs(logmult+X*L*k/N**2)<1e-8
assert len(seen)==3**p-1
for n in (41,101,401,1681):
    X=-2*n*n*(2*np.log(np.cos(np.pi/n))+np.log(np.cos(6*np.pi/n)))
    assert X<400

# Exact cyclic blur transition test on one and two coordinates, arbitrary complex record.
Nblur=17; step=np.zeros(Nblur);step[0]=.5;step[1]=step[-1]=.25

def BL(L):return np.real(np.fft.ifft(np.fft.fft(step)**L))
TV=[]
for _ in range(10):
    X=rng.normal(size=(Nblur,Nblur))+1j*rng.normal(size=(Nblur,Nblur));L0=6;L1=50
    B0=BL(L0);B1=BL(L1);B2=BL(L0+L1);assert np.linalg.norm(np.fft.ifft(np.fft.fft(B0)*np.fft.fft(B1)).real-B2)<1e-12
    def blur(X,L):
        h=np.fft.fft(BL(L));return np.fft.ifft2(np.fft.fft2(X)*h[:,None]*h[None,:])
    Y=blur(X,L0);Z=blur(Y,L1);W=blur(X,L0+L1)
    assert np.max(np.abs(Z-W))<1e-12
    assert np.abs(Z).sum()<=np.abs(Y).sum()+1e-11
    TV.append(float(np.abs(Z).sum()/np.abs(Y).sum()))
# Bare four-step phase arithmetic exact modulo odd N, no native kick claim.
for n in (41,101):
    inv=pow(8,-1,n);j=np.arange(n);M=np.exp(2j*np.pi*((-inv*(3*j[:,None]**2-2*j[:,None]*j[None,:]+3*j[None,:]**2))%n)/n)/np.sqrt(n)
    for sg in (-1,1):
        for a in range(n):
            b=(a+4*sg)%n
            K=M[:,a,None]*M[:,b,None].conj()*M[a,None,:]*M[b,None,:].conj(); demod=np.exp(2j*np.pi*((-sg*(6*a-j[:,None]-j[None,:])-12)%n)/n)
            # modular equality valid also wrapping for bare quadratic integer phases
            assert np.max(np.abs(K*demod-1/n**2))<1e-12
print(json.dumps({'force_count':len(seen),'N_force':41,'m':m,'active_pairs':p,'exact_Fourier_log_multiplier_error':max_mult_err,'max_additional_blur_TV_ratio':max(TV),'scope':'Finite modular, bare phase and positive observation controls; native asymptotic uses prior analytic inputs, not bare tests.'},indent=2,sort_keys=True))
