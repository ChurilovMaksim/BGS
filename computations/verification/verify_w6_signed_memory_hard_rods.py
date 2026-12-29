#!/usr/bin/env python3
"""Independent finite exact checks. Optimized execution is refused."""
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import product, combinations, permutations
from math import comb, prod, factorial
import json

if not __debug__:
    raise RuntimeError("optimized Python is unsupported; run without -O")

counts=Counter()
def guard(c,msg):
    if not c: raise RuntimeError(msg)
    counts[msg]+=1
def word(x,t,l): return tuple(x[(t+i)%len(x)] for i in range(l))
def rot(x,t): return word(x,t,len(x))
def canon(x): return min(rot(x,j) for j in range(len(x)))
def gi_add(a,b): return (a[0]+b[0], a[1]+b[1])
def gi_timesconj(a,b): return (a[0]*b[0]+a[1]*b[1], a[1]*b[0]-a[0]*b[1])
def gi_scale(a,n): return (a[0]*n,a[1]*n)
def mkzero():return (0,0)
def add(d,k,z): d[k]=gi_add(d.get(k,(0,0)),z)
def run():
  for m in range(2,7):
    points=list(product(range(2),repeat=m)); orbs=defaultdict(list)
    for x in points: orbs[canon(x)].append(x)
    bet={o: ((sum(j*(h+1) for j,h in enumerate(o))%5)-2, 1+(sum(o)%3)) for o in orbs}
    for l in range(1,min(4,m)+1):
      D=Counter(); sam=Counter(); R={}; u={}; A=0
      for o,xs in orbs.items():
        b=bet[o]; n=len(xs); ab=gi_timesconj(b,b)[0]; A+=ab*n*n; y=Counter(x[:l] for x in xs)
        for w,c in y.items():
          add(u,w,gi_scale(b,c))
          for v,e in y.items(): D[w,v]+=c*e*ab
      for x,y in product(points,repeat=2):
        ox,oy=canon(x),canon(y); w,v=x[:l],y[:l]
        z=gi_timesconj(bet[ox],bet[oy])
        if ox==oy:sam[w,v]+=z[0]
        else:add(R,(w,v),z)
      guard(sam==D and sum(D.values())==A,"exact-rooted-geometric-mass")
      for w,v in product(u,repeat=2):
        guard(gi_add(R.get((w,v),(0,0)),(D[w,v],0))==gi_timesconj(u[w],u[v]),"complex-rank-one-signed-identity")
      # Two arbitrary label coordinates: rank-one dark input tested with exact Gaussian integers.
      w,v=list(u)[:2]
      # u is a column; f = (conjugate(u_v), -conjugate(u_w)) gives u*f=0.
      test={w:(u[v][0],-u[v][1]),v:(-u[w][0],u[w][1])}
      fun=lambda x: test.get(x[:l],(0,0))
      observable=lambda x:gi_timesconj(bet[canon(x)],fun(x))
      dark=(0,0)
      for x in points: dark=gi_add(dark,observable(x))
      guard(dark==(0,0),"exact-dark-full-raw-amplitude")
      d2=0; r2=0
      for x,y in product(points,repeat=2):
        z=gi_timesconj(observable(x),observable(y))[0]
        if canon(x)==canon(y):d2+=z
        else:r2+=z
      guard(r2==-d2 and d2>=0,"actual-off-orbit-negative-dark-direction")
  for m in range(3,10):
    xs=list(product([-1,1],repeat=m)); N=len(xs)
    for l in range(1,m//2+1):
      for j in range(1,l+1):
        bases=list(combinations(range(l),j))
        def f(x,t): return sum(prod(x[(i+t)%m] for i in C) for C in bases)
        direct=F(sum(f(x,0)*sum(f(x,t) for t in range(m)) for x in xs),N*m*len(bases))
        expected=F(1,m)*(1+F(2*(l-j),j+1))
        guard(direct==expected,"exact-Bernoulli-chaos-overlap-spectrum")
        if j<l:
          other=list(combinations(range(l),j+1))
          cross=sum(f(x,0)*sum(sum(prod(x[(a+t)%m] for a in C) for C in other) for t in range(m)) for x in xs)
          guard(cross==0,"distinct-chaoses-orthogonal")
  for m in range(2,11):
    for k in range(2,5):
      hist=Counter()
      for starts in product(range(m),repeat=k):
        s=sorted(starts)
        g=min((s+[s[0]+m])[j+1]-s[j] for j in range(k))
        hist[g]+=1
      for d in range(1,m+1):
        admiss=sum(v for g,v in hist.items() if g>=d)
        closed= m*factorial(k-1)*comb(m-k*d+k-1,k-1) if m>=k*d else 0
        guard(admiss==closed,"labelled-circular-hard-rods")
  for m in range(3,9):
    points=list(product(range(2),repeat=m))
    for l in range(1,min(m,4)+1):
      avail=list(product(range(2),repeat=l))
      joint=Counter((x[:l],word(x,t,l)) for x in points for t in range(m)); den=m*len(points)
      model=lambda w,v:F(joint[w,v],den)
      # Direct suffix detector checks against all true overlap events and explicit collision under product.
      dist=F(1,2)*sum(abs(model(w,v)-F(1,len(avail)**2)) for w,v in product(avail,repeat=2))
      guard(dist<=min(1,F(2*l-1,m)),"IID-names-finite-TV-upper")
      for b in range(1,l+1):
        def hit(w,v):return any(w[-j:]==v[:j] or v[-j:]==w[:j] for j in range(b,l+1))
        near=min(1,F(2*(l-b)+1,m)); pe=sum(model(w,v) for w,v in product(avail,repeat=2) if hit(w,v)); qe=F(sum(hit(w,v) for w,v in product(avail,repeat=2)),len(avail)**2)
        guard(pe>=near and dist>=pe-qe,"exact-hidden-shift-suffix-test")
      # Hidden shuffle of two independent orbit-pairs, without looking at the assignments.
      if l<=2:
        K=len(avail)
        d2=F(0); pe=F(0); qe=F(0)
        for a,b,v,w in product(avail,repeat=4):
          mass=(model(a,v)*model(b,w)+model(a,w)*model(b,v))/2; ref=F(1,K**4)
          d2+=abs(mass-ref)/2
          if any(x==y for x in (a,b) for y in (v,w)):pe+=mass;qe+=ref
        guard(d2<=1-(1-min(1,F(2*l-1,m)))**2 and pe>=1-(1-F(1,m))**2 and d2>=pe-qe,"hidden-permutation-raw-product")
  # Multiset matching: count actual tuples directly; witness permutations overcount collisions.
  a=(1,3,7); lab=range(len(a))
  for r in range(1,5):
    m0=0; m1=0; wrong=0
    for pos in product(lab,repeat=r):
      for neg in product(lab,repeat=r):
        if sorted(pos)==sorted(neg):m0+=prod(a[i] for i in pos)
      pm=prod(a[i] for i in pos); m1+=pm*(factorial(r)//prod(factorial(n) for n in Counter(pos).values())); wrong+=pm*factorial(r)
    guard(m0==m1,"once-counted-hard-matched-measure")
    if r>1: guard(wrong>m0,"witness-overcount-negative-control")
  guard((1+1)**2-(1+1)==2 and (1-1)**2-(1+1)==-2,"identical-moduli-opposite-constant-test-sign-control")
  return dict(sorted(counts.items()))
if __name__=="__main__": print(json.dumps(run(),sort_keys=True,indent=2))
