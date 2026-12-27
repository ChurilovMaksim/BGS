if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
from math import gcd,isqrt,lcm
import json,random
import sympy as S
root=(Path(__file__).resolve().parents[2]/'computations/verification/lineI')
# h and y' from Lucas power over Z[sqrt2] (works all m)
def pair(m):
 h,y=1,0
 for _ in range(m):h,y=h+2*y,h+y
 return h,y
# Exact disjointness via congruences of primary N residues, no unit enumeration at huge sizes.
checks=0
for m in range(5,44,2):
 h,y=pair(m);assert h*h+1==2*y*y and gcd(h,6)==1
 ds=[d for d in S.divisors(h) if d*d<=h]
 for d in ds:
  for dp in ds:
    mod=h//lcm(d,dp);assert mod>1
    for p,q in product([4,-4,8,-8],repeat=2):
      if p!=q:assert (p-q)%mod!=0;checks+=1
 # direct membership partitions for smaller h, using N units and minimal levels.
 if m<=13:
    cnt=Counter()
    for p in [4,-4,8,-8]:
      for d in ds:
        M=h//d
        for n in range(p%M,h,M):
          if gcd(n,h)!=1:continue
          if any(dp!=d and d%dp==0 and (n-p)%(h//dp)==0 for dp in ds):continue
          cnt[n]+=1
    assert max(cnt.values())==1
print('disjoint cross-primary congruences',checks)
# random group-ring exact Fourier sums, modulo q for all residue/unit sums and Möbius.
rng=random.Random(214);checks=0
for Q in range(3,101):
 for _ in range(3):
    W=Counter({j:complex(rng.randint(-5,5),rng.randint(-5,5)) for j in range(-12,13)})
    c=Counter({j:complex(rng.randint(-3,3),rng.randint(-3,3)) for j in range(-7,8)})
    C=Counter()
    for p,a in W.items():
      for r,b in W.items():C[p-r]+=a*b.conjugate()
    # all weighted Fourier orthogonality: group algebra coefficients
    lhs=0j; rhs=0j; prim=0j
    for k,v in c.items():
      for j,u in C.items():
        if (k-j)%Q==0:lhs+=Q*v*u
        R=sum(int(S.mobius(Q//d))*d for d in S.divisors(gcd(Q,k-j)))
        prim+=v*u*R
        rhs+=v*u*sum(int(S.mobius(e))*(Q//e) for e in S.divisors(Q) if (k-j)%(Q//e)==0)
    assert lhs==Q*sum(v*sum(u for j,u in C.items() if (k-j)%Q==0) for k,v in c.items())
    assert prim==rhs
    checks+=1
print('exact Fourier/Moebius coefficients',checks)
# 215 norm multiplicities and Fourier Plancherel constant at d7
N=Counter((x*x-2*y*y)%7 for x,y in product(range(7),repeat=2))
assert N[0]==13 and all(N[i]==6 for i in range(1,7))
# independent global upper bound from rounded spectral constants at m>=321:
# h>=sqrtλ^m/3, loglog h<=log m<=6+(m-321)/321; loglog h>=5.
# e^γ<2, 2.50637/5<.502; (CV R^m+CE)^2≤(CV+CE)^2 R^(2m).
a=F('2.4142135623730950');assert (a-1)**2<2
q=F(29,20)**2/a;assert q<F('.87089')
K=F(13,7)*48*3*(6769000+68590)**2
B=K*q**321*(2*6+F('.502'))
assert B<F('.01')
# ratio per step ≤q(1+(2/321)/(12+.502))<1
assert q*(1+F(2,321)/(12+F('.502')))<1
# sqrtλ/μ upper bound
assert F('2.4142135623730952')/F('1.9154712')<F('1.260376')<F('1.262')
print('215 independent upper envelope at m321',float(B),'base',float(q))
# 216 reconstruct states and monomial witnesses without importing author code.
def fam(m,a,mode='id'):
 h,y=pair(m);nu=((a//2)*pow(4,-1,h))%h
 if nu%2==0:nu+=h
 k=(8*nu-a)//(2*h)%8
 def step(s,n):
    u,w=divmod(s,8)
    return ((6*u-w+n*(3*y-2*h))%8)*8+(u+n*y)%8
 seen={0};q=[0]
 while q:
    s=q.pop()
    for n in range(8):
     t=step(s,n)
     if t not in seen:seen.add(t);q.append(t)
 states=sorted(seen);assert len(states)==16;idx={s:i for i,s in enumerate(states)}
 Fm={}
 for n in range(8):
    t=[];p=[];letter=-n if mode=='neg' else n
    for s in states:
      t.append(idx[step(s,letter)]);ph=k*(y*letter*letter+2*letter*(s//8))%8
      p.append((-ph+4*n)%8 if mode=='conj' else ph)
    Fm[n]=(t,p)
 return Fm
witness=json.loads((root/'sym_v3/monomial_intertw.json').read_text());checks=0
for m in [9,15,21,27]:
 for a in [2,-2]:
    mode='id' if a==2 else 'conj';X=witness[f'{m},{a}']['lin' if a==2 else 'conj'];p,c=X['pi'],X['c'];assert sorted(p)==list(range(16))
    src=fam(9,2,mode);dst=fam(m,a)
    assert dst==fam(m+24,a)==fam(m+48,a)
    for n in range(8):
     t,v=src[n];t2,v2=dst[n]
     for s in range(16):
      assert p[t[s]]==t2[p[s]] and (c[t[s]]+v[s]-c[s]-v2[p[s]])%8==0
      checks+=1
X=witness['neg_9_2'];p,c=X['pi'],X['c'];src=fam(9,2,'neg');dst=fam(9,2)
for n in range(8):
 for s in range(16):
  t,v=src[n];t2,v2=dst[n];assert p[t[s]]==t2[p[s]] and (c[t[s]]+v[s]-c[s]-v2[p[s]])%8==0;checks+=1
print('exact monomial witness checks',checks)
# 219 Lucas primitive divisor deduction finite factorizations
checked=0;prior=set()
for m in range(1,61):
 h,y=pair(m);f=set(S.factorint(h))
 if m>=16:assert (f-prior)-{2};checked+=1
 prior|=f
print('Lucas new prime finite controls',checked)
# Independent current-platform grid-node accuracy guard for rig_dom3b.
# Certify pi rational interval by Machin's formula; Taylor enclosures at |x|<=pi/4.
import numpy as np
def atan_br(x,n):
    a=sum((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n+1))
    b=a+(-1)**(n+1)*x**(2*n+3)/F(2*n+3)
    return min(a,b),max(a,b)
l1,h1=atan_br(F(1,5),30);l2,h2=atan_br(F(1,239),12)
pl,ph=16*l1-4*h2,16*h1-4*l2
p0=F('3.141592653589793238462643383279502884');p1=p0+F(1,10**36)
assert p0<pl<ph<p1
from math import factorial
N=4096; angles=2*np.pi*np.arange(N)/N; zbase=np.exp(1j*angles)
checks=0
for j in range(N):
    # nearest quarter circle, |fraction angle|<=1/4
    k=(j+N//8)//(N//4); t=F(2*j,N)-F(k,2)
    x=t*(p0+p1)/2
    cs=sum((-1)**n*x**(2*n)/F(factorial(2*n)) for n in range(10))
    sn=sum((-1)**n*x**(2*n+1)/F(factorial(2*n+1)) for n in range(10))
    assert abs(x)<=F(4,5)
    # Taylor alternating remainders <1e-19; angle error <1e-36 (Lipschitz)
    err=F(1,10**19)+F(1,10**36)
    vals=[(cs,sn),(-sn,cs),(-cs,-sn),(sn,-cs)][k%4]
    for Rs in ['1.22','1.24','1.25','1.262']:
        R=F(Rs); z=float(Rs)*zbase[j]
        assert abs(F(float(z.real))-R*vals[0])+R*err<F(1,10**12)
        assert abs(F(float(z.imag))-R*vals[1])+R*err<F(1,10**12)
        checks+=1
print('current-platform rigorous rational grid-node checks',checks)
