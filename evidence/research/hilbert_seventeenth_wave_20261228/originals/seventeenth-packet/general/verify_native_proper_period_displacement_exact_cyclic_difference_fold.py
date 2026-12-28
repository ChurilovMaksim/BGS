"""Exact integer/rational cyclic-fold, lattice selection, and finite seam controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as Q
from random import Random
import json
rng=Random(892871)
I=(1,0,0,1);T=(3,2,4,3);Z=(0,0)
def va(a,b):return tuple(x+y for x,y in zip(a,b))
def vs(a,b):return tuple(x-y for x,y in zip(a,b))
def mm(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def ma(a,b):return tuple(x+y for x,y in zip(a,b))
def ms(a,b):return tuple(x-y for x,y in zip(a,b))
def mv(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def power(n):
    p=I
    for _ in range(n):p=mm(T,p)
    return p
def invact(A,x):
    d=A[0]*A[3]-A[1]*A[2]
    return (Q(A[3]*x[0]-A[1]*x[1],d),Q(-A[2]*x[0]+A[0]*x[1],d))
def integral(x):return all(Q(y).denominator==1 for y in x)
def advance(x,seq):
    out=[x]
    for v in seq:x=va(mv(T,x),v);out.append(x)
    return out
def fold(seq,k,h):
    m=k*h;A=power(h);P=(0,0,0,0)
    for a in range(k):P=ma(P,power(a*h))
    w=advance(Z,seq)[-1]
    sel=integral(invact(P,w))
    diff=[vs(seq[((a+1)%k)*h+j],seq[a*h+j]) for a in range(k) for j in range(h)]
    r0=invact(ms(I,power(m)),advance(Z,diff)[-1])
    rr=advance(r0,diff);assert rr[-1]==rr[0]
    assert integral(r0)==sel
    for j in range(h):assert tuple(sum(rr[a*h+j][i] for a in range(k)) for i in [0,1])==Z
    if sel:
      q=invact(P,w);ka=Z
      for a in range(k):ka=vs(advance(ka,seq[a*h:(a+1)*h])[-1],q)
      assert ka==Z
    return sel,rr[:-1],P
counts={'integer_equivalence':0,'selected_histories':0,'seam_history':0,'modular_lift':0}
for _ in range(600):
    k=rng.randint(2,7);h=rng.randint(1,8)
    seq=[(rng.randint(-2,2),rng.randint(-2,2)) for t in range(k*h)]
    if _%3==0:seq=seq[:h]*k
    sel,rr,P=fold(seq,k,h)
    assert max(abs(x) for r in rr for x in r)<10
    counts['integer_equivalence']+=1;counts['selected_histories']+=sel
# Closed modular path test. Small integer innovations permit short symmetric
# sup-radius2 aperture; recurrence uniqueness holds for N>=29.
for N,k,h in [(29,2,1),(29,2,3),(29,3,2),(41,5,1),(41,2,5),(53,3,2)]:
  m=k*h
  direct=via=0
  for bits in product(range(2),repeat=m):
    seq=[(i,0) for i in bits]
    sel,rr,P=fold(seq,k,h)
    assert max(abs(t) for r in rr for t in r)<=2
    w=advance(Z,seq)[-1];D=ms(I,power(m))
    # Integer modular closure. Enumerate actual initial labels.
    for d0 in product(range(N),repeat=2):
      if any((u-v)%N for u,v in zip(mv(D,d0),w)):continue
      path=[tuple(int(t)%N for t in x) for x in advance(d0,seq)[:-1]]
      s=[tuple(t%N for t in vs(path[((a+1)%k)*h+j],path[a*h+j])) for a in range(k) for j in range(h)]
      # Candidate z from every possible short initial lift, not from
      # the precomputed unique real solution.
      zcount=0
      for r0 in product(range(-2,3),repeat=2):
        z=tuple(t%N for t in vs(s[0],r0))
        if any(t%N for t in mv(P,z)):continue
        ok=True;rb=[]
        for t in range(m):
          c=mv(power(t),z)
          r=tuple((a-b+N//2)%N-N//2 for a,b in zip(s[t],c))
          if max(map(abs,r))>2:ok=False;break
          rb.append(r)
        if ok:
          zcount+=1
          assert all(tuple(x)==tuple(y) for x,y in zip(rb,rr));counts['modular_lift']+=1
      assert zcount==int(sel)
      # Arbitrary deterministic signed edge weights; equality of exact once-count sums.
      weight=1
      for t,(a,b) in enumerate(path):weight*=(-1 if ((a+2*b+t)%3==0) else 2)
      direct+=int(sel)*weight;via+=zcount*weight
      counts['seam_history']+=1
  assert direct==via
print(json.dumps(counts,sort_keys=True));print('PASS: exact finite fold and once-counted algebra only; no broad gap claimed.')
