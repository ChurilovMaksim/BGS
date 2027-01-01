"""Independent ternary cyclic-mask, analytic resolvent and irregular-clock diagnostics."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import json

def main():
 rng=np.random.default_rng(856773); rooted=zero=phase=interval=compressed=proj=0;worst=0.;peak=0.
 for n in (3,4,5,7,9):
  I=np.eye(n);W=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
  for m in (1,2,3,5,6):
   # arbitrary time-varying coincident, empty or disjoint coordinate detectors and bright split
   T=[]
   for s in range(m):
    p=rng.choice(n,size=rng.integers(0,n+1),replace=False);r=p[:len(p)//2]
    P=np.diag(np.isin(np.arange(n),p).astype(float)); R=np.diag(np.isin(np.arange(n),r).astype(float));T.append([I-P,P-R,R]);proj+=1
   val=0j
   for tags in product((0,1,2),repeat=m):
    M=I.astype(complex)
    for t in range(m):M=T[t][tags[t]]@W@M
    z=np.trace(M);val+=z;hits=[i for i in range(m) if tags[i]]
    if not hits:zero+=1;continue
    for s in hits:
     turn=list(range(s+1,s+m+1));F=sum(T[s][1:]).astype(complex);Y=F.copy()
     for t in turn:
      H=tags[t%m];Y=W@Y
      if H:
       P=sum(T[t%m][1:]);B=P@Y;Y=T[t%m][H]@B;F=Y.copy()
      else:Y=T[t%m][0]@Y
     e=abs(np.trace(Y)-z);assert e<1e-10;rooted+=1;worst=max(worst,e)
   assert abs(val-np.trace(np.linalg.matrix_power(W,m)))<1e-10
  # Non-normal contractions, unitary, high nonnormal Jordan and projection contraction.
  for typ in range(4):
   Z=(W if typ==0 else W@np.diag(rng.random(n)) if typ==1 else np.eye(n,k=1) if typ==2 else W@np.diag(np.arange(n)>=1));
   for b in range(1,n):
    P=I[:,:b];C=I[:,b:];Z0=C.conj().T@Z@C;R=P@P.conj().T
    A=I.astype(complex);B=np.eye(n-b,dtype=complex);M=180;diff=[]
    for m in range(1,M+1):
     A=Z@A;B=Z0@B;diff.append((np.trace(A)-np.trace(B))/m)
    s=sum(abs(x)**2 for x in diff);assert s<=np.pi**2*b*b/2+1e-10;phase+=M;peak=max(peak,s/(np.pi**2*b*b/2))
    for r in (.13,.7,.98):
     for t in (.23,1.9,3.8):
      z=r*np.exp(1j*t);H=P.conj().T@np.linalg.solve(I-z*Z,P);eig=np.linalg.eigvals(H);assert min(eig.real)>=.5-1e-10
      assert max(abs(np.angle(eig)))<=np.pi/2+1e-12;assert sum(np.angle(eig))<=np.pi*b/2+1e-12
    if typ!=0:continue
    # True contact tags p_m-q_m vs direct finite double Fourier coefficient extraction; clock dependent windows.
    E=np.diag((np.arange(n)>=b)&(np.arange(n)%2==0));Q=I-R-E
    L=13;zs=np.exp(2j*np.pi*np.arange(L)/L);mmax=9;fs=np.empty((mmax,L,L),complex)
    Fs=(Q[None,None,:,:]+zs[:,None,None,None]*E[None,None,:,:]+zs[None,:,None,None]*R[None,None,:,:])@Z
    Gs=(Q[None,:,:]+zs[:,None,None]*E[None,:,:])@Z;Gs=Gs[:,b:,b:]
    ap=np.broadcast_to(I,(L,L,n,n)).astype(complex).copy();aq=np.broadcast_to(np.eye(n-b),(L,n-b,n-b)).astype(complex).copy()
    for m in range(1,mmax+1):
     ap=Fs@ap;aq=Gs@aq;fs[m-1]=np.trace(ap,axis1=-2,axis2=-1)-np.trace(aq,axis1=-2,axis2=-1)[:,None]
     coeff=np.fft.fft2(fs[m-1])/L**2
     assert max(abs(coeff[:,0]))<1e-10 # terms with no bright count removed exactly
     lo,hi=sorted(rng.integers(0,m+1,size=2));l,h=sorted(rng.integers(0,m+1,size=2));G=sum(zs**(-int(k)) for k in range(lo,hi+1));H=sum(zs**(-int(k)) for k in range(l,h+1))
     assert abs(np.sum(coeff[lo:hi+1,l:h+1])-np.mean(fs[m-1]*G[:,None]*H[None,:]))<1e-10;interval+=1
     assert np.max(abs(coeff[lo:hi+1,l:h+1]))<n+1;compressed+=1
 print(json.dumps(dict(rooted_periodic_records=rooted,no_hit_records=zero,moving_detectors=proj,nonnormal_phase_bound_coefficients=phase,per_clock_rectangular_extractions=interval,bright_free_compressions=compressed,maximum_root_error=worst,maximum_normalized_phase_energy=peak),sort_keys=True))
if __name__=='__main__':main()
