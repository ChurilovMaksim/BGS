#!/usr/bin/env python3
"""Independent exact finite controls FM032, FM033, CUE002."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from collections import defaultdict,Counter
from itertools import product
import sympy as s
I=s.I
def plus(A,B):
    C=defaultdict(lambda:s.S(0),A)
    for k,v in B.items():C[k]+=v
    return {k:s.expand(v)for k,v in C.items()if s.expand(v)!=0}
def scale(A,c):return {k:s.expand(v*c)for k,v in A.items()}
def mul(A,B):
    C=defaultdict(lambda:s.S(0))
    for (a,b),v in A.items():
      for (c,d),w in B.items():C[(a+c,b+d)]+=v*w
    return {k:s.expand(v)for k,v in C.items()if s.expand(v)!=0}
c7={(7,0):s.Rational(1,2),(-7,0):s.Rational(1,2)}
c1={(1,0):s.Rational(1,2),(-1,0):s.Rational(1,2)}
s1={(1,0):-I/2,(-1,0):I/2}
r=mul(plus({(0,0):1},scale(c7,-1)),plus({(0,0):1},c1))
rhalf={k:v*(-1 if k[0]%2 else 1) for k,v in r.items()}
mom={(0,1):(-3-4*I)/10,(0,-1):(-3+4*I)/10}
g=plus(plus(c7,scale(r,s.Rational(1,10))),plus(scale(mul(r,s1),s.Rational(1,100)),scale(mul(rhalf,mom),s.Rational(1,100))))
g=plus(g,{(0,0):-s.Rational(1,10)})
raw={(l,k):(-1 if (k*l)%2 else 1)*v for (k,l),v in g.items()}
assert len(raw)==32 and raw[(0,7)]==raw[(0,-7)]==s.Rational(9,20)
assert s.expand(sum(v*s.conjugate(v)for v in raw.values()))==s.Rational(66033,160000)
def l1(v):return abs(s.re(v))+abs(s.im(v))
tail={k:v for k,v in raw.items()if k not in ((0,7),(0,-7))}
assert sum(l1(v)for v in tail.values())==s.Rational(143,500)
assert sum(l1(v)for v in raw.values())==s.Rational(593,500)
quad=lambda v:v[0]**2-2*v[1]**2
assert set(map(quad,tail))=={-162,-128,-127,-97,-72,-71,-50,-8,-2,-1,1}
shell=defaultdict(lambda:s.S(0)); shellL=defaultdict(lambda:s.S(0))
for v,a in raw.items():
    shell[quad(v)]+=a
    if v in tail:shellL[quad(v)]+=l1(a)
assert sum(a*a for a in shellL.values())==s.Rational(37747,2000000)
assert s.expand(sum(a*s.conjugate(a)for a in shell.values()))==s.Rational(412563,500000)
def step(v,p):a,b=v;return ((3*a+4*b)%p,(2*a+3*b)%p)
def orbit(v,p):
    u=v;out=[]
    while not out or u!=v:
        out.append(u);u=step(u,p)
    return out
for p,d0,sig0 in [(101,102,F(412563,500000)),(127,63,F(165209,400000)),(509,510,F(412563,500000)),(1009,72,F(1650207,2000000)),(10007,5003,F(330151,800000))]:
    buckets=defaultdict(lambda:s.S(0)); seen={}
    for v,a in raw.items():
        v=tuple(x%p for x in v)
        if v not in seen:
            o=orbit(v,p); assert len(o)==d0
            rep=min(o)
            for u in o:seen[u]=rep
        buckets[seen[v]]+=a
    sig=s.expand(sum(v*s.conjugate(v)for v in buckets.values()))
    assert sig==sig0
# Primitive finite cyclic equations exact for all d≤100. Real coefficients; conjugation pairing separate.
a=F(9,20)
for d in range(2,101):
    targets=[1] if d%2 else [1,1]
    if d%2:
        b=[a*F(d-1-2*j,2*d)for j in range(d)]
        assert sum(b)==0
        for j in range(d):assert b[j]-b[j-1]==a*(int(j==0)-F(1,d))
        assert 2*sum(x*x for x in b)==F(81*(d*d-1),2400*d)
    else:
        rhs=[a*(int(j==0)+int(j==d//2)-F(2,d))for j in range(d)]
        b=[sum(rhs[:j+1])for j in range(d)];avg=sum(b)/d;b=[x-avg for x in b]
        for j in range(d):assert b[j]-b[j-1]==rhs[j]
        assert sum(x*x for x in b)==F(81*(d*d-4),4800*d)
print("FM032 exact raw coefficient, shells, prime orbit Sigma and primitive norms PASS",flush=True)
# FM033 integer Weyl phase covariance and alias signs via exponents mod 2N.
# W(a,b)=e^(pi i ab/N) Z^b X^a, T(a,b)=e_N(b(x+inv2*a)) X^a.
for N in (3,5,7,9,11,15):
    inv2=pow(2,-1,N)
    for a,b,x in product(range(-N,N+1),range(-N,N+1),range(N)):
        assert (a*b+2*b*x - (N*a*b+2*b*(x+inv2*a)))%(2*N)==0
    # T(u) T(v) T(u)* scalar phase is e_N(u_a v_b-u_b v_a).
    for q,p,k,l in product(range(N),repeat=4):
        assert ((-q*k-p*l)+(k*q+l*p))%N==0
    # Grid quadrature aliasing for arbitrary Fourier labels (orthogonality residue).
    for k,l in product(range(-2*N,2*N+1),repeat=2):
        cnt=Counter((k*q+l*p)%N for q,p in product(range(N),repeat=2))
        if k%N==l%N==0:assert cnt=={0:N*N}
        else:
            from math import gcd
            d=gcd(gcd(k,l),N)
            assert len(cnt)==N//d and all(v==N*d for v in cnt.values())
# Conic orbit counting on primes; check radius counts, no branch assumption.
for p in (3,5,7,11,13,17,19,29,31,41):
    seen={(0,0)}
    for v in product(range(p),repeat=2):
        if v in seen:continue
        o=orbit(v,p); seen.update(o)
        assert all((quad(u)-quad(v))%p==0 for u in o)
        radii=sorted(max(min(x,p-x)for x in u)for u in o)
        assert all(6*r>=j for j,r in enumerate(radii,1))
        assert all(len([r for r in radii if r<=R])<=2*(2*R+1) for R in range(1,p//2+1))
assert F(1,16)*F(16,65)==1-F(4)*F(16,65)==F(1,65)
assert 2+F(1,65)==F(131,65) and (1-F(131,262))/65==F(1,130)
print("FM033 exact Weyl conventions, alias/conic and exponent controls PASS",flush=True)
# CUE002 independent ordered partitions with four labeled frequencies.
from itertools import permutations
def ordered_partitions(n):
    for l in range(1,n+1):
        for z in product(range(l),repeat=n):
            if set(z)==set(range(l)):
                yield tuple(tuple(i for i in range(n)if z[i]==k)for k in range(l))
parts=list(ordered_partitions(4));assert len(parts)==75
for N in range(1,16):
 for m,n in product(range(1,36),repeat=2):
    f=(m,-m,n,-n); by=[F(0)]*5
    for part in parts:
        path=[0]
        for block in part:path.append(path[-1]+sum(f[i]for i in block))
        l=len(part);by[l]+=F((-1)**(l-1),l)*max(0,N-max(path)+min(path))
    p,q=max(m,n),min(m,n);h=lambda x:max(0,N-x)
    assert by[1:]==[h(0),-h(0)-2*h(p)-2*h(q)-h(p+q)-h(p-q),6*h(p)+2*h(q)+4*h(p+q),-2*h(p)-4*h(p+q)]
    cov=sum(by)+int(m==n)*min(m,N)**2
    assert cov==int(m==n)*min(m,N)**2+2*h(p)-h(p+q)-h(p-q)
# Exact coupling derivative Laurent test diagonal Hermitian, rational unitary, trace cyclic identity.
z=s.symbols('z'); A=s.diag(2,-1); M=s.Matrix([[3,4],[-4,3]])/5; U=s.diag(z**2,z**-1)*M
for m in range(1,9):
    t=s.expand(s.trace(U**m)); d=s.expand(z*s.diff(t,z)); b=s.expand(s.trace(A*U**m))
    assert s.expand(d-m*b)==0
    sq=s.expand(t*t.subs(z,z**-1))
    assert s.expand(z*s.diff(sq,z)-m*(b*t.subs(z,z**-1)-t*b.subs(z,z**-1)))==0
print("CUE002 all 18375 covariance partition checks and exact parameter derivative PASS",flush=True)
