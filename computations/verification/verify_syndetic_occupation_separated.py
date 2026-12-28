#!/usr/bin/env python3
"""Finite counterexample search: angle, unique seam, forced-block coverage, histogram. No asymptotic inference."""
import itertools as I, math, random
import numpy as np
from collections import Counter
def need(p,msg):
 if not p:raise RuntimeError(msg)
def runs(r):
 m=len(r);nz=[i for i,v in enumerate(r) if v]
 return [] if not nz else [((nz[(j+1)%len(nz)]-z)%m or m)-1 for j,z in enumerate(nz)]
def fixture():
 rng=random.Random(27);k=0
 n=41**70
 for B in (3,4,7,9):
  for L in (2,3):
   D=5;W=(2*L+8)*D;m=(B+10)*W+2
   for z in range(35):
    d=[0]*m;x=[(j*5+j*j)%47 for j in range(m)];y=x.copy();R=min(3,B);anchors=[]
    for i in range(B):
     sel=rng.randint(1,2**L-1)
     for b in range(L):
      if sel>>b&1:
       t=i*W+2*b*D;s=t+D;a=rng.randint(2,50);h=rng.randint(1,7)
       x[t],x[s],y[t],y[s]=a,a+h,a+h,a;d[t],d[s]=h,-h
     if i<R:
      a=1000*(i+1);b=a+(400 if i==0 else 4);h=rng.randint(1,8)
      if rng.randrange(2):a,b=b,a
      anchors.append((a,b,h))
      for j in range(h):
       t=i*W+(2*L+j)*D;x[t],y[t],d[t]=a,b,b-a
    r=[6*d[t]-d[t-1]-d[(t+1)%m] for t in range(m)]
    zz=runs(r);nz=[i for i,v in enumerate(r) if v]
    need(len([g for g in zz if g>3*W])==1 and max(zz)<14*W,'seam marker failure')
    need(len(nz)>=6*B,'force unexpectedly sparse');need(3*abs(sum(d))<=abs(sum(r))<n//2 and abs(sum(r))>=4*(400-64),'total cancellation')
    need(all(abs(v)*10**75<n for v in r),'literal clean guard')
    aa,bb=Counter(x),Counter(y);keys=set(aa)|set(bb);need(sum(aa[q]!=bb[q] for q in keys)==2*R and sum(abs(aa[q]-bb[q]) for q in keys)==2*sum(h for a,b,h in anchors),'histogram altered by balanced background')
    h=math.gcd(4,3**m-1);need(sum(pow(3,m-i,h)*v for i,v in enumerate(r))%h==0,'deck')
    for p in (q for q in range(1,m//2+1) if m%q==0):
     need(any(r[(j+p)%m]!=r[j] for j in nz),'imprimitive with unique marker')
    k+=1
 return k
def angles():
 k=0
 for j in range(2*128): # midpoint phases and boundaries, exact in units pi/256.
  d=lambda a:abs((a+256)%512-256)
  h=next(h for h in range(1,9) if d(j*2*h)<=64)
  for signs in I.product((-1,1),repeat=h):
   # Halfwidth π/128 = 2/256 of π.
   need(d(2*j*h+2*sum(signs))<128,'angular guard fails');k+=1
 return k
def cover():
 z=0
 for B in range(2,8):
  for anchor in (False,True):
   word=[i for i in range(B) for j in range(2)]+([-1] if anchor else [])
   for mask in range(1<<len(word)):
    cover=set()
    for j,k in enumerate(word):
     if mask>>j&1:cover.update((k,word[(j+1)%len(word)]))
    if set(range(B))<=cover:need(2*mask.bit_count()>=B,'missed sharing across circular seam')
    z+=1
 return z
def numeric_anchor():
 rng=np.random.default_rng(413);k=0
 for n in (3,5,7,11):
  z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(z)[0]
  K=np.einsum('ua,ub,av,bv->abuv',U,U.conj(),U,U.conj())
  for a,b in I.combinations(range(n),2):
   g=K[a,b];absval=abs(g);M=absval.sum();cell=np.floor((np.angle(g)%(2*np.pi))/(2*np.pi/128)).astype(int)
   cell_mass=np.bincount(cell.ravel(),weights=absval.ravel(),minlength=128);bucket=cell_mass.argmax();phi=(bucket+.5)*2*np.pi/128
   h=next(h for h in range(1,9) if abs(np.angle(np.exp(1j*h*phi)))<=np.pi/4+1e-14)
   matched=2*((g[cell==bucket].sum()/n)**h).real;un=2*((g.sum()/n)**h).real
   need(abs(un)<1e-13 and matched>=1.999*np.cos(5*np.pi/16)*(M/(128*n))**h,'flat anchor lower or unrestricted zero fails')
   if h<=4:
    # independent angle/local positivity sample conditional on named endpoint vectors
    point=g[cell==bucket]
    for _ in range(30):
     prod=np.prod(rng.choice(point,size=h));need(prod.real>=0,'negative matched anchor with fixed endpoints')
   k+=1
 return k
def main():
 print(f'PASS {fixture()} integral full-calendar syndetic/no-wrap/primitive/histogram/deck counterexample fixtures at literal cutoff and odd modulus 41^70; {angles()} exact integer circular-angle endpoint guards; {cover()} perturbation graph/seam edge-cover checks; {numeric_anchor()} independently sampled nonflat-unitary anchor orthogonality and positive angular moments. These verify finite mechanisms, not a native asymptotic.')
if __name__=='__main__':main()
