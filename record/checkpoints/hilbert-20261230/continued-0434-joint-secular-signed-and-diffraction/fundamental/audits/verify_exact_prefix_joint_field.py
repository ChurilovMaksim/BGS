#!/usr/bin/env python3
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('requires assertions')
import math,json,itertools
from collections import Counter
import numpy as np
rng=np.random.default_rng(9452882); C=Counter(); S={}
def ck(t,k):
 if not t: raise AssertionError(k)
 C[k]+=1
def maxv(k,x):S[k]=max(S.get(k,0.),float(x))
for n in [149,361,757,1451]:
 for pp in [(3,5),(7,4,9,6),(5,13,3,7)]:
  blocks=np.rint(np.linspace(0,n,len(pp)+1)).astype(int); points=[];runs=[];pmax=max(pp)
  for lo,hi,p in zip(blocks,blocks[1:],pp):
   # Irregular full spectra, including atom pairs separated far below a unit.
   xs=np.sort(rng.uniform(.004,p-.004,p)); xs[1]=xs[0]+1e-5; full=(hi-lo)//p
   points.extend((lo+np.arange(full)[:,None]*p+xs[None,:]).ravel());start=lo+full*p; points.extend(start+np.arange(hi-start)+.47);runs.append((lo,start,p,xs))
  points=np.sort(points);ck(len(points)==n and np.min(np.diff(points))>0,'integer blocks and regular fill preserve exact cardinality and simplicity')
  grid=np.unique(np.r_[0,n,np.linspace(0,n,151),points,np.nextafter(points,-np.inf)]);F=np.searchsorted(points,grid,side='right');baseerr=np.abs(F-grid).max();ck(baseerr<=pmax,'global cumulative discrepancy bounded by largest prototype')
  for delnum in (1,n//11,n//4,n//2,n-1):
   idx=np.arange(n+1);rank=idx*delnum//n;rm=np.diff(rank).astype(bool);kk=n-delnum;z=points[~rm];actual=np.searchsorted(z,grid,side='right');exact=F-rank[F];ck(np.all(actual==exact) and np.abs(actual-kk*grid/n).max()<=baseerr+1+1e-12,'sorted deletion CDF including jumps from both sides')
   for h in range(1,21):ck(abs(np.exp(2j*np.pi*h*z/n).sum())<=2*np.pi*h*(baseerr+1)+1e-10,'actual complex retained traces vs primitive')
  for lo,hi,p,q in runs:
   for f in (.15,.26,.41,.58,.77,.89):
    a=lo+f*(hi-lo);dist=min(a-lo,hi-a)
    for w in (.7j,-.17+.54j,.36+1.3j,.29+2.5j):
     if dist<=abs(w):continue
     H=np.pi/n/np.tan(np.pi*(points-a-w)/n); ref=np.pi/p/np.tan(np.pi*(q-(a-lo)-w)/p); e=abs(H.sum()-ref.sum());b=12*(pmax+1)/(dist-abs(w)); ck(e<=b,'direct finite cotangent joint inhomogeneous-block tail vs reference');maxv('max_observed_ratio_to_safe_tail_bound',e/b)
     for x in (-1.6,.2,1.3):
      directly=sum(abs(y-a-x)<.25 for y in points); rep=sum(abs(v+k*p-(a-lo)-x)<.25 for v in q for k in range(-1,int((hi-lo)/p)+2));ck(directly==rep or dist<=abs(x)+.25,'interior microscopic observations and local motif agree')
# Direct finite angular integration of bounded passive transform (not markov p-moments).
aa=(np.arange(4096)+.133)/4096;zs=np.exp(2j*np.pi*aa)
for mass in (.001,.032,.31,.89):
 for T in (1,3,8):
  phi=np.exp(2j*np.pi*rng.uniform(size=T)); ws=rng.dirichlet(np.ones(T))*mass
  for r in (.11,.52,.91,.979):
   Y=np.pi*((phi+r*zs[:,None])/(phi-r*zs[:,None])@ws)
   for t in (.04,.25,1.37,7.1):
    test=(Y/(t+Y)).real; rhs=np.pi*mass/(t+np.pi*mass);ck(test.min()>=-1e-12 and np.all((abs(Y)<t)|(test>.5-2e-13)) and abs(test.mean()-rhs)<5e-14,'weak-L1 harmonic majorant mean and threshold across 4096 angles')
# Matrix-rank confusion: rank-one change of boundary in a shift moves all phases.
for n in (5,9,17,29):
 U=np.roll(np.eye(n,dtype=complex),1,axis=0);V=U.copy();V[0,-1]*=-1;ear=np.angle(np.linalg.eigvals(U))% (2*np.pi);ebr=np.angle(np.linalg.eigvals(V))%(2*np.pi);d=np.abs(np.angle(np.exp(1j*(ear[:,None]-ebr[None,:]))));ck(np.linalg.matrix_rank(U-V)==1 and abs(d.min()-np.pi/n)<2e-13,'low matrix rank is not few shared eigenangles or same-origin field closeness')
# Equiangular samples invariant under reflection b→π−b prove same (r,shape)
# marginal of opposing couplings, but sign of conditional centered field differs.
for m in (12,20,36,64,100):
 k=np.arange(m);b=(k+.5)*2*np.pi/m;mirror=m//2-k-1;ck(np.max(abs(np.sin(b)-np.sin(b[mirror])))<2e-15 and np.max(abs(np.cos(b)+np.cos(b[mirror])))<2e-15 and np.all(np.sign(np.cos(b))==-np.sign(np.cos(b[mirror]))),'exact reflection pairs yield equal point marginal, opposite conditional drift association')
print(json.dumps({'scope':'Finite interface controls; stable joint law is not a native BGS proof.','counts':dict(C),'metrics':S},sort_keys=True,indent=2))
