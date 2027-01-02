import json, math
import numpy as np
rng=np.random.default_rng(20270102)
def check(b):
    if not b: raise RuntimeError('failed')
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def probabilities(n,V):
    seed=np.exp(-np.pi*np.minimum(np.arange(n),n-np.arange(n))**2/n).astype(complex);seed/=np.linalg.norm(seed)
    arr=[]
    for q in range(n):
        x=np.roll(seed,q).conj()[:,None]*V
        arr.append(abs(np.fft.fft(x,axis=0))**2)
    return np.concatenate(arr,axis=0)
def stats(n,theta,P):
    C=P.T@P-1; check(np.max(abs(C.sum(0)))<1e-8)
    m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=16*np.maximum(0,1-4*abs(m/n-1.5))**2
    phases=np.exp(1j*theta[:,None]*m); centered=P@phases-phases.mean(0)
    direct=n*np.mean(abs(centered)**2,axis=0)
    gram=np.einsum('im,ij,jm->m',phases.conj(),C,phases).real/n
    M=(phases*w)@phases.conj().T/n
    av=float(w@direct/n); dual=float(np.trace(C@M).real/n)
    check(np.max(abs(direct-gram))<2e-8);check(abs(av-dual)<1e-8)
    return dict(traceC_over_N=float(np.trace(C)/n),C_op_over_N=float(np.linalg.eigvalsh(C)[-1]/n),B_avg=av,max_B=float(np.max(direct)),max_identity_error=float(np.max(abs(direct-gram))),dual_error=abs(av-dual)),m,direct
rows=[]
for n in (41,81,121,181):
    M=max(4,2*int(np.log(n)/2));q=n//M;d=q*M//2
    V=np.zeros((n,n),complex);V[:d,:d]=unitary(d);V[d:,d:]=unitary(n-d)
    centers=np.arange(M)*2*np.pi/M
    theta=np.concatenate([np.repeat(centers[::2],q),np.repeat(centers[1::2],q),rng.uniform(0,2*np.pi,n-q*M)])+np.arange(n)*n**-4
    P=probabilities(n,V)
    s,m,B=stats(n,theta,P); mask=(m%(M))==M//2
    check(np.all(B[mask]/n>.2)); check(s['traceC_over_N']<8)
    s.update(N=n,M=M,min_special_B_over_N=float(min(B[mask])/n),special_count=int(mask.sum()),B_avg_over_N_over_M=s['B_avg']/(n/M)); rows.append(s)
    s2,mm,B2=stats(n,np.arange(n)*2*np.pi/n,probabilities(n,np.eye(n)))
    s2.update(N=n,case='position_clock',traceC_over_NsqrtN=s2['traceC_over_N']/np.sqrt(n)); rows.append(s2)
    seed=np.exp(-np.pi*np.minimum(np.arange(n),n-np.arange(n))**2/n)**2; seed/=seed.sum(); expected=n*abs(np.fft.fft(seed)[mm%n])**2
    check(np.max(abs(B2-expected))<1e-9)
    s2['position_DFT_error']=float(np.max(abs(B2-expected)))
print(json.dumps(rows,sort_keys=True,indent=2))
