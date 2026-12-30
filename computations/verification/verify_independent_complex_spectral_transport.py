#!/usr/bin/env python3
"""Independent nonnormal Schur transport, similarity and pole controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json, math
import numpy as np
from scipy.linalg import schur, svdvals, expm
from scipy.optimize import linear_sum_assignment
rng=np.random.default_rng(62504301)
ct=sims=poles=antic=0; ratio=0.; worst=0.
def mat(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def unitary(n):return np.linalg.qr(mat(n))[0]
def hs(w):return np.linalg.norm(w,'fro')/math.sqrt(len(w))
for n in (2,3,7,17,41):
 for _ in range(12):
  U=unitary(n);l=np.linalg.eigvals(U);D0=mat(n);D0*=.49/np.linalg.norm(D0,2)
  for eps in (.001,.02,.4,1.):
   W=U+eps*D0;delta=hs(W-U);T,Q=schur(W,output='complex');lam=np.diag(T);r=abs(lam);sig=svdvals(W);V=Q@np.diag(lam/r)@Q.conj().T
   assert abs(np.sum(np.log(r))-np.sum(np.log(sig)))<1e-10
   a=hs(W-V)**2;b=np.mean(sig**2-1-2*np.log(sig));c=5*np.mean((sig-1)**2);assert a<=b+1e-12 and b<=c+1e-12 and c<=5*delta**2+1e-12
   # Explicit optimal assignment in shortest cylindrical logarithmic coordinates.
   ang=np.angle(lam[:,None]/l[None,:]);d2=(n/(2*np.pi))**2*(ang**2+np.log(r[:,None])**2)
   row,col=linear_sum_assignment(d2);rms=math.sqrt(np.mean(d2[row,col]));ratio=max(ratio,rms/(n*delta));assert rms<=2*n*delta+1e-10;ct+=1
  # Direct complex nonnormal A and exact coboundary.
  A=mat(n);A/=np.linalg.norm(A,2);Ai=A.copy();As=[]
  for _ in range(9):As.append(Ai);Ai=U@Ai@U.conj().T
  for L in (1,3,9):
   At=sum(As[:L])/L;B=sum(((L-j-1)/L)*As[j] for j in range(L-1)) if L>1 else np.zeros_like(A)
   assert np.linalg.norm(B-U@B@U.conj().T-(A-At))<1e-12
   for h in (.2+1.1j,-.7+.3j,2.1-.4j):
    t=1j*h/(n*11);W=expm(-t*B)@expm(t*A)@U@expm(t*B);err=np.linalg.norm(W-(np.eye(n)+t*At)@U,2);den=abs(t)**2*L;worst=max(worst,err/den);assert err<=20*den*np.exp(20*abs(t)*L);sims+=1
# Anticommuting unitary involution: spectrum fixed even with complex nonnormality.
for k in (1,2,4):
 U=np.diag([1]*k+[-1]*k);X=mat(k);A=np.block([[np.zeros((k,k)),X],[X.conj().T,np.zeros((k,k))]]);A=A/np.linalg.norm(A,2)
 for h in (.1+3j,-2-1.1j,5.2+.1j):
  S=expm(1j*h*A/(2*k))@U;assert np.linalg.norm(S@S-np.eye(2*k))<1e-12;antic+=1
# Compensated cotangent and high-field kernels; two-ended affine limit.
for n in (7,17,41):
 for w in (-.7+.31j, 1.4-.2j, -.3j):
  for z,z0 in ((.1+2j,3j),(-.7+3.1j,1.5j)):
   x=w+n*np.arange(-30001,30002);s=np.sum(1/(x-z)-1/(x-z0));exact=np.pi/n*(1/np.tan(np.pi*(w-z)/n)-1/np.tan(np.pi*(w-z0)/n));assert abs(s-exact)<8*abs(z-z0)/(n*n*30001)+1e-12
   for R in (1e3,1e5):
    for sign in (-1,1):
     x=sign*R+w;val=(1+(x.real)**2)*(1/(x-z)-1/(x-z0));assert abs(val-(z-z0))<.03
   poles+=1
print(json.dumps(dict(schur_matching=ct,max_ratio_to_Ndelta=ratio,complex_similarity=sims,max_remainder_over_t2T=worst,anticommuting=antic,pole_compensation=poles),sort_keys=True))
