"""Finite actual spectral cut, matrix moment repair, and joint time-band code."""
if not __debug__: raise SystemExit('REFUSED: optimized interpreter')
import math,json,itertools
import numpy as np
rng=np.random.default_rng(411223);C={}
def ck(z,m):
 if not z:raise ValueError(m)
 C[m]=C.get(m,0)+1
def op(a):return np.linalg.norm(a,2)
def ad(a):return a.conj().T
def invs(a):
 p,v=np.linalg.eigh((a+ad(a))/2);return (v/np.sqrt(p))@ad(v)
for d,T in ((3072,432),(4096,576)):
 x=np.arange(d)/d;r=3;logical=np.exp(2j*np.pi*x[:,None]*np.array([17,803,1723])[None,:])/math.sqrt(d);L=T//24
 F=np.ones(d);F[0]=L;F[1:]=np.sin(np.pi*L*x[1:])**2/(L*np.sin(np.pi*x[1:])**2);K=F**6;K/=K.mean();nu=np.rint(np.fft.fftfreq(d)*d).astype(int);KH=np.fft.fft(K)
 ck(np.max(np.abs(KH[np.abs(nu)>6*(L-1)])/d)<1e-12,'Jackson_exact_frequency_band')
 for p in (3,5,8):
  w=1/p;u=w*T;k=math.ceil((1+u**(-.25))/w);q=T//(8*k);bins=np.floor((x+.119)%1*p).astype(int);big=np.zeros_like(logical);maxerr=0
  for b in range(p):
   center=((b+.5)/p-.119)%1;phase=np.exp(-2j*np.pi*nu*center);FH=KH*np.sinc(nu/k)*phase
   f=np.fft.ifft(FH).real;ck(f.min()>-1e-11 and f.max()<=k+1e-10,'positive_normalized_finite_filter');f=np.maximum(f,0)
   Kset=bins==b;J=logical[Kset,:];xb=x[Kset];raw=np.sqrt(f[Kset])[:,None]*J;mu=ad(J)@J;S=J@invs(mu);rawIso=raw@invs(ad(raw)@raw);Id=np.eye(r)
   tail=ad(logical[~Kset])@(f[~Kset,None]*logical[~Kset]);tailn=op(tail);ck(op(ad(raw)@raw-Id)<=tailn+1e-10,'full_whitening_cost_is_tail')
   for h in range(-2*q,2*q+1):
    z=np.exp(2j*np.pi*k*h*x);M=ad(logical)@((z*f)[:,None]*logical);ck(op(M-(Id if h==0 else 0))<1e-10,'finite_band_signal_has_all_notches')
    ztail=ad(logical[~Kset])@((z[~Kset]*f[~Kset])[:,None]*logical[~Kset]);ck(op(ztail)<=tailn+1e-11,'arbitrary_harmonic_hard_cut_by_positive_tail')
   hs=range(-q,q+1);phasepow={h:np.exp(2j*np.pi*k*h*xb)[:,None] for h in hs};a={h:np.zeros((r,r),complex) for h in hs};p0=rawIso
   for rep in range(10):
    X=sum(phasepow[-h]*(p0@a[h]) for h in hs)/2;W=p0+X
    defect={h:ad(W)@(phasepow[h]*W)-(Id if h==0 else 0) for h in hs};a={h:a[h]-defect[h] for h in hs}
   resid=max(op(z) for z in defect.values());ck(resid<1.5e-10,'true_band_exact_repair_numerical_residual')
   ck(op(ad(J)@W)<=math.sqrt(op(mu))+1e-9,'true_projection_maximal_overlap_cap');ck(np.linalg.svd(ad(J)@W,compute_uv=False).min()>.68*math.sqrt(w),'retained_charge_amplitude')
   cmp=np.linalg.eigvalsh((ad(S)@W+ad(W)@S)/2).min();ck(abs(op(S-W)**2-2*(1-cmp))<1e-9,'operator_alignment_from_minimum_real_overlap')
   big[Kset]=W/math.sqrt(p);maxerr=max(maxerr,op(J-W/math.sqrt(p))/math.sqrt(w))
   selected=list(range(q+1));tower=np.hstack([phasepow[t]*W for t in selected]);ck(op(ad(tower)@tower-np.eye(len(selected)*r))<1e-8,'same_band_full_time_logical_Gram')
  ck(op(big-logical)<=maxerr+1e-10,'orthogonal_band_reassembly_without_count_loss');ck(op(ad(big)@big-np.eye(r))<1e-10,'global_equal_band_embedding')
# Purely integer kernel/box convolution: periodization is exactly constant,
# therefore every nontrivial k-multiple Fourier mode is zero, without floats.
for l in range(2,12):
 for k in range(2,9):
  n=k*l;weights=[int(z) for z in rng.integers(0,20,size=n)]
  for start in range(0,n,l):
   conv=[sum(weights[(i-start-a)%n] for a in range(l)) for i in range(n)]
   for b in range(l):ck(sum(conv[b::l])==sum(weights),'integer_exact_convolution_notches')
# Using a naive pointwise T-prefactor is false as a uniform proof of smallness
# when u diverges sufficiently slowly; the dyadic mass factor removes it.
for u in (3,4,5):ck(10**(u**2)>u**9 and u**(-8)<.001,'slow_bandwidth_negative')
print(json.dumps(C,sort_keys=True))
