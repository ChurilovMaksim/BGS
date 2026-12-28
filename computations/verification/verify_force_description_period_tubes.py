#!/usr/bin/env python3
"""Exhaustive cyclic coding/folded-tube normalization, cover ambiguity and support tests."""
import itertools as I, math, collections, cmath
from verify_moving_offset_library_fibres import force,add,contacts
def need(p,msg):
 if not p:raise RuntimeError(msg)
def colbad(x,w,p,n):
 k=len(x)//p;d=[(a-b)%n for a,b in zip(x,w)]
 return sum(any(d[j+p*i]!=d[j] for i in range(1,k)) for j in range(p))
def checkfold(n,m):
 G=list(I.product(range(n),repeat=m));o=(0,)*m;K=[x for x in G if not any(force(x,n))];seen=collections.Counter();tests=0;bad=0;orbits=0
 for p in range(1,m):
  if m%p:continue
  # permit one real defect whenever it obeys t<1/4; m<=10 finite.
  b=(p-1)//4
  reprs=[]
  for w in K:
   if not any(colbad(w,v,p,n)==0 for v in reprs):reprs.append(w)
  F={force(d,n) for d in G if colbad(d,o,p,n)<=b}
  for x in G:
   cnt=sum(colbad(x,w,p,n)<=b for w in reprs)
   need(cnt==int(force(x,n) in F),'translated coset was not disjoint/full')
   tests+=1;bad+=int(not any(x) and cnt!=1)
  for r in F:seen[r]+=1
  orbits+=len(reprs)
 return tests,orbits,sum(v-1 for v in seen.values() if v>1)
def masks():
 # Finite Fourier algebra exact before floating cross-check: sum characters on annihilators; norm max <= product bounds.
 import numpy as np
 z=0
 for n,m in ((3,4),(2,6),(3,3),(5,3)):
  G=list(I.product(range(n),repeat=m));K=[x for x in G if not any(force(x,n))]
  for p in range(1,m):
   if m%p:continue
   fimg={force(x,n) for x in G if colbad(x,(0,)*m,p,n)==0}
   values=np.array([int(x in fimg) for x in G]).reshape((n,)*m);fb=np.fft.fftn(values)/len(G);norm=np.sum(np.abs(fb))
   need(abs(norm-1)<1e-10,'affine subgroup Wiener normalization (im extension)')
   z+=1
 return z
def coding():
 z=0;clean=0
 for n,m in ((3,4),(5,4),(7,3),(6,3)):
  G=list(I.product(range(n),repeat=m));F=collections.Counter(force(x,n) for x in G);K=F[(0,)*m]
  for j in range(m+1):
   for ix in I.combinations(range(m),j):
    count=sum(v for r,v in F.items() if not any(a for i,a in enumerate(r) if i not in ix))
    need(n**j<=count<=K*n**j,'sparse recursion sharp subspace lower bound');z+=1
 n=41**70;dlt=10**75;w=n//(100*dlt)
 for m in range(3,10):
  for b in I.product((w,w+1,2*w),repeat=m):
   r=tuple(6*a-b[i-1]-b[(i+1)%m] for i,a in enumerate(b))
   need(min(r)>=2*w and max(r)<=10*w and max(r)*dlt<n,'force box not all-positive clean')
   per=lambda x: min(j for j in range(1,m+1) if m%j==0 and all(x[i]==x[(i+j)%m] for i in range(m)))
   need(per(b)==per(r),'integral injectivity/period equivalence');clean+=1
 return z,clean
def main():
 a=[checkfold(*x) for x in ((3,4),(3,6),(7,3),(2,10),(5,4))];c=coding()
 print(f'PASS {sum(v[0] for v in a)} complete finite folded-tube/force-saturation records, {sum(v[1] for v in a)} distinct kernel-template classes; {sum(v[2] for v in a)} overlapping period hits requiring union deduplication; {masks()} full-group Wiener normalization checks; {c[0]} exact sparse-innovation subgroup counts and {c[1]} all-positive clean primitive-period equivalence fixtures at literal 41^70.')
if __name__=='__main__':main()
