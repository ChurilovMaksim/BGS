"""Referee tests independently cover changing-offset Gram, Cauchy-Binet and all partial clocks."""
import json,math,cmath,itertools as I
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(7633)
def logdelta(z):
 return sum(2*math.log(abs(z[j]-z[i])) for j in range(len(z)) for i in range(j))
def weights(n):
 m=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=np.maximum(0,4-16*abs(m/n-1.5))**2;return m,w
subset=gram=matrix=cells=geom=0;worst=0.
for L in range(2,13):
 z=np.exp(2j*np.pi*np.arange(L)/L)
 for R in range(L+1):
  vals=[math.exp(logdelta(z[list(a)])) for a in I.combinations(range(L),R)]
  avg=L**R/math.comb(L,R)
  assert abs(sum(vals)/len(vals)-avg)<=2e-10*max(1,avg);subset+=1
 for k in (2,3,7):
  for R in range(L):
   n=k*L+R;Q=n/L;xx=np.arange(k+1)*.25/(k+1)
   anchors=[z*np.exp(2j*np.pi*t/n) for t in xx[:k]]
   zz=np.concatenate(anchors+[z[:R]*np.exp(2j*np.pi*xx[k]/n)])
   terms=n*math.log(L)
   if R: terms+=logdelta(z[:R])-R*math.log(L)
   for i in range(k):
    for j in range(i+1,k):terms+=2*L*math.log(abs(np.expm1(2j*np.pi*(xx[i]-xx[j])/Q)))
    if R:terms+=2*R*math.log(abs(np.expm1(2j*np.pi*(xx[i]-xx[k])/Q)))
   diff=abs(logdelta(zz)-terms);worst=max(worst,diff)
   assert diff<1e-8;matrix+=1
   assert L*k*(k-1)+2*k*R<=n*Q
for n in (8,13,22,35):
 for k in range(2,min(n,12)+1):
  for j in range(8):
   ell=rng.uniform(.5,4);pts=np.sort(rng.uniform(0,ell,k));v=np.exp(2j*np.pi*np.outer(pts,np.arange(n))/n)/np.sqrt(n)
   # QR avoids catastrophe in high-order small Gram determinants.
   g=np.linalg.qr(v.T)[1];logdet=2*sum(np.log(abs(np.diag(g))))
   refined=2*sum((l*math.log(2*math.pi)-math.lgamma(l+1)) for l in range(k))+2*sum(math.log(pts[b]-pts[a]) for a in range(k) for b in range(a+1,k))
   # Tiny singular values below roundoff: only compare when the exact local conditional factor is resolvable.
   if abs(np.diag(g)).min()>1e-11:
    assert logdet<=refined+4e-4;gram+=1
for n in (41,61,83,151):
 for j in range(40):
  M=rng.choice(np.arange(2,n),size=rng.integers(1,8));X=np.sort(rng.uniform(0,n,n));S=np.linalg.norm
  dx=abs(X[:,None]-X[None,:]);dx=np.minimum(dx,n-dx)
  L=min(17,n//2);s=n//L
  # Exact averaged (over cell offset) same-cell probability on n circle; all cut sites differences validated.
  binlen=n/s; boundaries=np.sort(np.unique(np.r_[0,np.mod(X,binlen),binlen]))
  av=0.
  for a,b in zip(boundaries,boundaries[1:]):
   t=(a+b)/2;inds=np.floor(np.mod(X-t,n)/binlen+1e-12).astype(int);cnt=np.bincount(inds,minlength=s)
   av+=(b-a)/binlen*cnt@cnt
  expected=np.maximum(0,1-dx/binlen).sum()
  assert abs(av-expected)<1e-8;cells+=1
  buckets=np.bincount(np.floor(X).astype(int),minlength=n);z=buckets[buckets>0]
  assert sum(z*z*np.log(z))+1e-10>=sum(z*z)*math.log(sum(z*z)/n);geom+=1
print(json.dumps(dict(subset_discriminant_Cauchy_Binet_identities=subset,one_incomplete_track_resultants=matrix,
 maximum_log_resultant_error=worst,refined_true_fourier_Gram_interpolation_tests=gram,
 adaptive_coarse_averaging_replays=cells,occupancy_entropy_Jensen_tests=geom),indent=2))
