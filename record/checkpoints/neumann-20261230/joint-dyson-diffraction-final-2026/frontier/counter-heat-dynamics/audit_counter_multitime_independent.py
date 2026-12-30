#!/usr/bin/env python3
"""Independent finite signed cotangent and Eynard-Mehta multitime checks, not native dynamics."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import itertools, numpy as np, json
def req(b,t):
    if not b:raise RuntimeError(t)
rng=np.random.default_rng(8145)
cot=triple=wrong=signpairs=0;worst=0.
for n in range(6,70):
    m=np.arange(n);v=np.zeros(n);v[1:]=np.pi/n/np.tan(np.pi*m[1:]/n)
    truth=-1j*np.pi*(1-2*m/n);truth[0]=0
    req(np.max(abs(np.fft.fft(v)-truth))<2e-13,"all finite circle cotangent multipliers");cot+=n
    x=np.sort(rng.random(n)*n);y=np.sort(rng.random(n)*n)
    dd=x-y
    for i,j in itertools.combinations(range(n),2):
        f=lambda t:np.pi/n/np.tan(np.pi*t/n)
        q=(np.sign(dd[i])-np.sign(dd[j]))*(f(x[i]-x[j])-f(y[i]-y[j]))
        req(q<=1e-12,"same interval after lift, signed contraction");signpairs+=1
for n,M in ((5,3),(7,3),(7,5),(9,3)):
    pos=np.arange(n);freq=np.arange(-(n//2),n//2+1);F=np.exp(2j*np.pi*pos[:,None]*freq/n)/np.sqrt(n)
    occ=abs(freq)<=M//2;E=1-np.cos(2*np.pi*freq/n)
    phi=F[:,occ];ss=list(itertools.combinations(range(n),M));P=np.array([np.linalg.det(phi[list(s)]) for s in ss])
    ind=np.array([[int(j in s) for j in pos] for s in ss]);dt=.76
    H=(F*np.exp(-dt*E))@F.conj().T
    G=np.array([[np.linalg.det(H[np.ix_(s,t)]) for t in ss] for s in ss])
    trans=(G*P[None,:]/P[:,None]*np.exp(dt*np.sum(E[occ]))).real
    req(np.min(trans)>-1e-11 and np.max(abs(np.sum(trans,axis=1)-1))<1e-11,"Slater Markov normalization")
    stat=abs(P)**2;req(abs(sum(stat)-1)<1e-12 and max(abs(stat@trans-stat))<1e-12,"stationary DPP")
    def kernel(t,s,bad=False):
        if t>=s:coeff=occ*np.exp((t-s)*dt*E)
        else:coeff=(occ.astype(int) if bad else -(~occ).astype(int))*np.exp((t-s)*dt*E)
        return (F*coeff)@F.conj().T
    blocks={(t,s,bad):kernel(t,s,bad) for t in range(3) for s in range(3) for bad in (False,True)}
    calc=np.zeros((n,n,n))
    for ix,x in enumerate(pos):
        first=(stat*ind[:,x])@trans
        for y in pos:calc[x,y,:]=((first*ind[:,y])@trans)@ind
    for xs in itertools.product(pos,repeat=3):
        ks=lambda bad:np.array([[blocks[t,s,bad][xs[t],xs[s]] for s in range(3)] for t in range(3)])
        d=abs(np.linalg.det(ks(False))-calc[xs]);worst=max(worst,float(d));req(d<1e-12,"three layers vs exact same-path Slater Markov observable")
        wrong+=int(abs(np.linalg.det(ks(True))-calc[xs])>.0001);triple+=1
req(wrong>1000,"time/empty control genuinely fails")
print(json.dumps(dict(status='PASS',cotangent_modes=cot,signed_pairs=signpairs,same_path_triples=triple,wrong_backward_empty=wrong,max_triple_err=worst),indent=2,sort_keys=True))
