"""Finite constituent checks for raw all-r collective/affine calendar reduction.
Uses exact permutation/offset algebra and finite synthetic matrix checks.
No simulation of native semiclassical asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations, combinations
from fractions import Fraction
from math import gcd
from random import Random
import numpy as np
rng=Random(19311937); rn=np.random.default_rng(19311937)

def cycles(p):
    seen=set();out=[]
    for i in range(len(p)):
        if i in seen:continue
        cur=[];a=i
        while a not in seen:
            seen.add(a);cur.append(a);a=p[a]
        out.append(cur)
    return out

def inv(p):return tuple(p.index(i) for i in range(len(p)))
def comp(p,q):return tuple(p[q[i]] for i in range(len(p)))
def shorter(p,a):
    if p[a]==a:return p
    q=list(p);q[p.index(a)]=p[a];q[a]=a;return tuple(q)
def scalar_project(coeff,a,N):
    out={}
    for p,w in coeff.items():
        q=shorter(p,a);z=w if p[a]==a else w/N
        out[q]=out.get(q,Fraction(0))+z
    return {p:w for p,w in out.items() if w}
def traceless_project(p,N):
    coeff={p:Fraction(1)}
    for a in range(len(p)):
        for q,w in scalar_project(coeff,a,N).items():coeff[q]=coeff.get(q,Fraction(0))-w
        coeff={q:w for q,w in coeff.items() if w}
    return coeff

def gram(p,q,N):return Fraction(N**len(cycles(comp(inv(p),q))),N**len(p))
def inner(a,b,N):return sum(x*y*gram(p,q,N) for p,x in a.items() for q,y in b.items())

def matperm(p,N):
    states=list(product(range(N),repeat=len(p)));idx={x:i for i,x in enumerate(states)};M=np.zeros((len(states),len(states)),complex);pinv=inv(p)
    for j,x in enumerate(states):M[idx[tuple(x[pinv[a]] for a in range(len(p)))],j]=1
    return M

projection_cases=derangements=gram_checks=0
for r in range(1,6):
  ps=list(permutations(range(r)));ds=[p for p in ps if all(p[a]!=a for a in range(r))]
  for N in (3,7,41):
    projected={}
    for p in ps:
        v=traceless_project(p,N)
        if p in ds:
            assert v.get(p)==1 and all(q==p or any(q[a]==a for a in range(r)) for q in v)
            delta=dict(v);delta[p]-=1
            assert inner(delta,delta,N)<=Fraction(r*r,N*N)
            projected[p]=v;derangements+=1
        else:assert not v
        projection_cases+=1
    for p in ds:
        for q in ds:
            if r>=5 and p!=q and rng.randrange(3):continue
            v=inner(projected[p],projected[q],N)
            assert abs(v-int(p==q))<=Fraction(2*r+1,N)+Fraction(r*r,N*N)
            gram_checks+=1
print('Exact projected permutation cases / derangements retained / Gram bounds:',projection_cases,derangements,gram_checks)
# Direct finite partial trace identity in physical basis.
partial_cases=0
for r,N in [(2,3),(3,2),(3,3),(4,2)]:
    states=list(product(range(N),repeat=r));idx={x:i for i,x in enumerate(states)}
    for p in permutations(range(r)):
        M=matperm(p,N)
        for a in range(r):
            X=np.zeros_like(M)
            for i,x in enumerate(states):
              for j,y in enumerate(states):
                if x[a]!=y[a]:continue
                X[i,j]=sum(M[idx[x[:a]+(t,)+x[a+1:]],idx[y[:a]+(t,)+y[a+1:]]] for t in range(N))/N
            target=matperm(shorter(p,a),N)*(1 if p[a]==a else 1/N)
            assert np.max(abs(X-target))<1e-12;partial_cases+=1
print('Direct physical permutation scalar-projection matrices:',partial_cases)

# Exact unit coefficient and equal-offset mass for actual derangement supports.
primitive_checks=count_checks=0
for r in range(2,7):
    ps=[p for p in permutations(range(r)) if all(p[a]!=a for a in range(r))]
    for p in ps:
      for i,j in combinations(range(r),2):
        coeff=[0]*r;coeff[p[i]]+=1;coeff[i]-=1;coeff[p[j]]-=1;coeff[j]+=1
        for N in (3,5,9,15,41):
            assert any(gcd(c,N)==1 for c in coeff)
            primitive_checks+=1
        if r<=4:
            for N in (3,5):
                count=sum((x[p[i]]-x[i]-x[p[j]]+x[j])%N==0 for x in product(range(N),repeat=r))
                assert N*count==N**r;count_checks+=1
print('Derangement offset equalities with unit coefficient / exact 1/N masses:',primitive_checks,count_checks)

# Exact collective seam rotation overlap via physical tensor permutations.
seam_cases=commute_cases=0
for r,N in [(2,3),(3,2),(3,3),(4,2)]:
    U,_=np.linalg.qr(rn.normal(size=(N,N))+1j*rn.normal(size=(N,N)));sigma=tuple((a+1)%r for a in range(r));R=matperm(sigma,N)
    for p in permutations(range(r)):
        if any(p[a]==a for a in range(r)):continue
        P=matperm(p,N);tau=comp(inv(p),comp(sigma,comp(p,inv(sigma))))
        for _ in range(4):
            b=[rng.randrange(6) for _ in range(r)];W=np.array([[1]],complex)
            for z in b:W=np.kron(W,np.linalg.matrix_power(U,z))
            direct=np.trace(P.conj().T@R@W@P@W.conj().T@R.conj().T)/N**r
            h=[b[inv(sigma)[p[a]]]-b[inv(sigma)[a]] for a in range(r)]
            factor=np.prod([np.trace(np.linalg.matrix_power(U,sum(h[a] for a in cyc))) for cyc in cycles(tau)])/N**r
            assert abs(direct-factor)<1e-11
            assert abs(direct)<=N**(len(cycles(tau))-r)+1e-12
            if tau==tuple(range(r)):
                simple=np.prod([np.trace(np.linalg.matrix_power(U,b[p[a]]-b[a]))/N for a in range(r)])
                assert abs(direct-simple)<1e-11;commute_cases+=1
            seam_cases+=1
print('Collective cyclic seam contractions / commutative rotations:',seam_cases,commute_cases)

# Variable nested affine comparison and exact finite obstruction to arbitrary
# sparse refinements preserving a pure-calendar global exponential claim.
loss_cases=0
for n in (5,11,17):
    U,_=np.linalg.qr(rn.normal(size=(n,n))+1j*rn.normal(size=(n,n)))
    for _ in range(30):
        rs=[];ps=[]
        for j in range(3):
            r=int(rn.integers(2,n+1));p=int(rn.integers(1,r+1));inds=rn.permutation(n)
            R=np.zeros(n);P=np.zeros(n);R[inds[:r]]=1;P[inds[:p]]=1;rs.append(R);ps.append(P)
        x=(rn.normal(size=n)+1j*rn.normal(size=n))*ps[0];x/=np.linalg.norm(x)
        y=ps[1]*(U@x);z=rs[1]*(U@x)
        lp=1-np.linalg.norm(ps[2]*(U@y))**2;lr=1-np.linalg.norm(rs[2]*(U@z))**2
        assert lr<=3*lp+1e-12;loss_cases+=1
# Exact rational analogous example with rotation 3/5,4/5 and refined v.
W=((Fraction(1),0,0),(0,Fraction(3,5),Fraction(4,5)),(0,Fraction(4,5),Fraction(-3,5)))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def pv(x):
    v=(Fraction(3,5),Fraction(4,5),Fraction(0));c=sum(a*b for a,b in zip(x,v));return tuple(c*a for a in v)
def p0(x):return x[0],x[1],0
def p1(x):return 0,0,x[2]
x=(Fraction(1),Fraction(0),Fraction(0));x=pv(mv(W,x));x=p1(mv(W,x));x=pv(mv(W,x));c=x[0];assert c>Fraction(1,10)
for _ in range(50):x=p0(mv(W,x));assert x[0]==c
print('Variable nested losses / sparse refinement invariant coefficient:',loss_cases,c)

# Opposite-pair affine factorization: coordinatewise exact enumeration.
factor_cases=0
for N in (3,5,7):
    for r in range(2,6):
      for _ in range(8):
        q=rng.randrange(1,r//2+1);ids=list(range(r));rng.shuffle(ids);pairs=[(ids[2*j],ids[2*j+1]) for j in range(q)];singles=ids[2*q:]
        counts=[0]*N
        for x in product(range(N),repeat=r):
            if all((x[i]+x[j])%N==0 for i,j in pairs):
                c=sum(x)%N;assert c==sum(x[a] for a in singles)%N;counts[c]+=1
        for c in range(N):
            ns=sum(sum(x)%N==c for x in product(range(N),repeat=len(singles)))
            assert counts[c]==N**q*ns;factor_cases+=1
print('Exact opposite-pair plus singleton affine factorization counts:',factor_cases)
print('PASS: finite constituents only; no native W6 asymptotic simulation.')
