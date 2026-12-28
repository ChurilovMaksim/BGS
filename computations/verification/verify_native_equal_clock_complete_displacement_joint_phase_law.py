"""Exact finite controls: Gaussian integer convolution, rerooting, geometric subtraction, and conditional grid coupling."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from random import Random
from fractions import Fraction as Q
import json
rng=Random(882001)
Z=(0,0); ONE=(1,0); units=((1,0),(0,1),(-1,0),(0,-1))
def add(a,b): return a[0]+b[0],a[1]+b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,b): return a[0]*b,a[1]*b
def n2(a): return a[0]**2+a[1]**2
def sm(a):
    s=Z
    for x in a:s=add(s,x)
    return s
def mp(a):
    s=ONE
    for x in a:s=mul(s,x)
    return s
def xor(a):
    s=0
    for x in a:s^=x
    return s
def chi(x,k):return (-1)**((x&k).bit_count()%2)
def ft(f,k):return sm(scale(a,chi(x,k)) for x,a in enumerate(f))
def norm2(a):return sum(n2(x) for x in a)
def tv(a,b):
    return sum(abs(a.get(x,0)-b.get(x,0)) for x in set(a)|set(b))/2
ct=dict(fourier=0,parseval=0,reroot=0,collision=0,conditional=0,grid=0)
for D,r,rep in [(4,2,20),(4,3,20),(8,2,15),(8,3,15),(8,4,8),(16,3,4)]:
  for _ in range(rep):
    # All geometric orbits are the two-cycles {2j,2j+1}; exact reroot modulus.
    w=[rng.randint(1,4) for j in range(D//2) for _ in (0,1)] # replace with common values on each pair
    w=[w[x//2*2] for x in range(D)]
    B=sum(a*a for a in w); S=sum(w)
    fs=[[scale(rng.choice(units),w[x]) for x in range(D)] for j in range(r)]
    F=[[ft(f,k) for k in range(D)] for f in fs]
    vs=list(product(range(D),repeat=r-1))
    T={}; C={}; W={}; G={}
    for v in vs:
      u=(0,)+v
      terms=[mp(fs[j][x^u[j]] for j in range(r)) for x in range(D)]
      good=[len({(x^u[j])//2 for j in range(r)})==r for x in range(D)]
      T[v]=sm(terms)
      C[v]=sm(terms[x] for x in range(D) if good[x])
      W[v]=sum(mp((w[x^u[j]],0) for j in range(r))[0] for x in range(D) if good[x])
      G[v]=sum(mp((w[x^u[j]],0) for j in range(r))[0] for x in range(D) if not good[x])
    check=[]
    for k in vs:
      actual=sm(scale(T[v], __import__('functools').reduce(lambda a,j:a*chi(v[j],k[j]), range(r-1),1)) for v in vs)
      rhs=mp([F[0][xor(k)]]+[F[j+1][k[j]] for j in range(r-1)])
      assert actual==rhs; check.append(rhs); ct['fourier']+=1
    nt=norm2(T.values())
    assert D**(r-1)*nt==norm2(check)
    for j in range(r):
      assert nt<=max(map(n2,F[j]))*B**(r-1); ct['parseval']+=1
      # Invertible rebase by removing slot j and translating every other slot.
      zz={(tuple(((0,)+v)[i]^((0,)+v)[j] for i in range(r) if i!=j)) for v in vs}
      assert len(zz)==len(vs); ct['reroot']+=1
    a=[sum(w[x]*w[x^v] for x in range(D) if x//2==(x^v)//2) for v in range(D)]
    assert sum(a)==2*B and max(a)<=B and sum(x*x for x in a)<=2*B*B
    for i,j in combinations(range(r),2):
      arr=[]
      for v in vs:
        u=(0,)+v
        arr.append(sum(mp((w[x^u[l]],0) for l in range(r))[0] for x in range(D) if (x^u[i])//2==(x^u[j])//2))
      assert sum(x*x for x in arr)<=B**(r-2)*sum(x*x for x in a); ct['collision']+=1
    from math import comb
    assert sum(x*x for x in G.values())<=comb(r,2)**2*2*B**r
    H=sum(W.values())
    assert H>=S**r-comb(r,2)*2*B*S**(r-2)
    for v in vs:
      assert n2(add(T[v],scale(C[v],-1)))<=G[v]**2
      assert n2(C[v])<=W[v]**2
    # Conditional mean CS with integer squared-norm majorants.
    # A true arbitrary mask of fixed Gaussian-integer coefficients:
    V={v:rng.choice(units+(Z,)) for v in vs}
    assert n2(sm(mul(V[v],C[v]) for v in vs))<=norm2(V.values())*norm2(C.values()); ct['conditional']+=1

# Exact discrete analogue of the arbitrary adaptive hard-grid jitter coupling.
# Direct uniform collar masses are used (rather than continuous collar volume).
for _ in range(70):
  M=12; r=2; J=rng.choice([2,3,4,6]); step=M//J
  grid=list(product(range(M),repeat=r))
  weights=[rng.randint(0,8) for x in grid]; tot=sum(weights)
  p={x:Q(a,tot) for x,a in zip(grid,weights)}
  u={x:Q(1,M**r) for x in grid}
  off=tuple(rng.randrange(M) for j in range(r))
  jitter=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
  jp=[Q(6,10),Q(1,10),Q(1,10),Q(1,10),Q(1,10)]
  def bx(x):return tuple(((x[j]-off[j])%M)//step for j in range(r))
  q={x:Q(0) for x in grid}; mismatch=Q(0); tail=Q(0)
  dp=rng.choice([0,1])
  for x in grid:
    for s,b in zip(jitter,jp):
      y=tuple((a+c)%M for a,c in zip(x,s)); amt=p[x]*b
      q[y]+=amt
      if bx(x)!=bx(y):mismatch+=amt
      if max(map(abs,s))>dp:tail+=amt
  collar={y for y in grid if any(min((y[j]-off[j])%step, (off[j]-y[j])%step)<=dp for j in range(r))}
  assert mismatch<=tail+sum(q[y] for y in collar)
  def push(a):
    out={}
    for x,b in a.items():out[bx(x)]=out.get(bx(x),0)+b
    return out
  pp=push(p); qp=push(q); up=push(u)
  assert all(a==Q(1,J**r) for a in up.values())
  assert tv(pp,qp)<=mismatch and tv(qp,up)<=tv(q,u)
  assert tv(pp,up)<=2*tv(q,u)+tail+sum(u[y] for y in collar)
  ct['grid']+=1
print(json.dumps(ct,sort_keys=True)); print('PASS: exact finite algebra only; no native W6 oscillatory limit asserted.')
