if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import gcd
import sympy as s
# 949 chirp autocorrelation and color-filter support on all shifts by exact exponent counts.
# Z_d exponent units pi/(2d), primitive 4d root. Pair phase linear in x.
cnt=0
for d in [2,4,6,8,10,12]:
    for r,t in product(range(2*d),range(d)):
        for a,b in product(range(2),repeat=2):
            ex=Counter((2*q*r-4*p*t)%(4*d) for q in range(a,2*d,2) for p in range(b,d,2))
            trivial=(2*r)%(2*d)==0 and (2*t)%d==0
            if trivial: assert len(ex)==1
            else:
                z=s.symbols('z')
                assert s.rem(sum(c*z**k for k,c in ex.items()),s.cyclotomic_poly(4*d,z),z)==0
            cnt+=1
print('949 exact ordered-color chirp polarizations:',cnt)
# 950 Fourier profile convolution on finite groups is exact character cancellation.
cnt=0
for N in [3,5,7,9,11]:
    for v,w in product(range(N),repeat=2):
        for i,j in product(range(N),repeat=2):
            ex=Counter((v*i+w*j-(v*x+w*y))%N for x,y in product(range(N),repeat=2))
            if v==w==0:assert ex=={0:N*N}
            else:assert all(ex[k]==ex[(k+gcd(N,v,w))%N] for k in range(N))
            cnt+=1
print('950 finite mesh character orthogonality controls:',cnt)
# 951 true bare run midpoint; no run of excessive no-wrap duration at fixed small rho.
A=s.Matrix([[3,2],[4,3]])
def center(x,N):return (x+N//2)%N-N//2
cnt=0
for N in [7,13,41,67,101]:
    for q,p in product(range(-N//10,N//10+1),repeat=2):
        if not (q or p):continue
        x=(q,p)
        for _ in range(2*N.bit_length()+4):
            if max(map(abs,x))*8>=N:break
            y=tuple(int(z) for z in A*s.Matrix(x))
            xp=tuple(center(z,N) for z in y)
            if max(map(abs,xp))*8<N:assert xp==y
            x=xp
        else:raise AssertionError((N,q,p))
        cnt+=1
print('951 finite mandatory macro visits:',cnt)
# 952 exact inhomogeneous recursion telescoping (signed, complex rational).
z=s.I;cnt=0
for bs in product([0,F(1,3),z/2],repeat=5):
    ds=[F((-1)**k,k+2) for k in range(5)];x=s.Rational(2,5);xs=[x]
    for b,d in zip(bs,ds):xs.append(s.expand(b*xs[-1]+d))
    for H in range(1,6):
        out=s.prod(bs[-H:])*xs[-H-1]+sum(s.prod(bs[k+1:])*ds[k] for k in range(5-H,5))
        assert s.expand(out-xs[-1])==0
        cnt+=1
print('952 exact chronological source recursions:',cnt)
# 953 support inclusion-exclusion with 3 unequal noncommuting signed matrices.
G=s.Matrix([[1,2],[0,-1]]);Hs=[s.Matrix([[0,-2],[1,1]]),s.Matrix([[3,0],[-1,0]])]
Ms=[G]+Hs;cnt=0
for L in range(1,7):
  groups={}
  for w in product(range(3),repeat=L):
    E=frozenset(x-1 for x in w if x);Z=s.eye(2)
    for x in w:Z=Ms[x]*Z
    groups[E]=groups.get(E,s.zeros(2))+Z
  for E,Z in groups.items():
    V=s.zeros(2);e=list(E)
    for bits in product([0,1],repeat=len(e)):
      D=[j for j,b in zip(e,bits) if b]
      V+=(-1)**(len(e)-len(D))*(G+sum((Hs[j] for j in D),s.zeros(2)))**L
    assert V==Z;cnt+=1
print('953 exact noncommuting support groups:',cnt)
# 954 finite nondeterministic tracking witness equals reachable subset (masks, not number of witnesses).
colors=range(3);subsets=[frozenset(i for i in colors if m>>i&1) for m in range(1,8)]
cnt=0
for E in product(subsets,repeat=4):
  for h in product([1,2],repeat=3):
    R=E[0]
    for i,l in enumerate(h,1):R=E[i]&frozenset(b for a in R for b in colors if (b-a)%3<=l)
    brute=any(all((b-a)%3<=l for a,b,l in zip(w,w[1:],h)) for w in product(*E))
    assert bool(R)==brute;cnt+=1
print('954 exact existential tracking masks:',cnt)
# 955 coherent half-chord cancellation and alias cocycle exact.
J=s.Matrix([[0,1],[-1,0]]); S=A.T
assert J*A==S.inv()*J
cnt=0
for Z,x,y in product([s.Matrix([F(1,7),F(3,5)]),s.Matrix([F(-1,3),F(5,8)]),s.Matrix([0,1])],repeat=3):
    X=x-J*A*Z/2;Y=y-J*Z/2
    assert S*X-Y==S*x-y
    cnt+=1
print('955 exact coherent center half-chord cancellation:',cnt)
