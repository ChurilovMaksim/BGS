if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import itertools as it
import sympy as S
from math import comb,gcd
from collections import Counter
from fractions import Fraction
N=3
v=S.Matrix([1,2,3]); U=S.eye(N)-2*v*v.T/(v.T*v)[0]
assert U.T*U==S.eye(N)
Q=S.kronecker_product(U,U)
color=[(i-j)%N for i in range(N) for j in range(N)]
P=[S.diag(*[int(c==d) for c in color]) for d in range(N)]
J=S.Matrix.vstack(*[Q*p for p in P]); W=S.Matrix.hstack(*[S.eye(N*N) for p in P])
assert W*J==Q
# marked lag-two graph b=c-mu*a; exact one-register coefficient
A=S.zeros(N**3,N**3)
b=1; mu=2
for a,d,c in it.product(range(N),repeat=3):
    if (c-mu*a)%N==b:
        A[d*N*N:(d+1)*N*N,a*N*N:(a+1)*N*N]+=P[c]*Q*P[d]
M=J*W+A # mark t=2
assert W*A*J==sum((P[(mu*a+b)%N]*Q**2*P[a] for a in range(N)),S.zeros(N*N))
def amp(x): return S.prod(U[x[(i+1)%len(x)],x[i]] for i in range(len(x)))
cases=0
for m in range(1,5):
    paths=list(it.product(range(N),repeat=m)); a={x:amp(x) for x in paths}
    out=S.S(0)
    for x,y in it.product(paths,repeat=2):
        d=[(i-j)%N for i,j in zip(x,y)]
        marks=sum((d[(j+1)%m]-mu*d[(j-1)%m])%N==b for j in range(m))
        out+=a[x]*a[y]*2**marks
        cases+=1
    assert out==S.trace(M**m),(m,out,S.trace(M**m))
    if m>=2:
        for h in range(1,m):
            t1=sum((S.trace(p*Q**h*p*Q**(m-h)) for p in P),S.S(0))
            t2=N**2*sum((sum((U**(h-m))[i,j]*(U**h)[i,j] for i,j in it.product(range(N),repeat=2) if (i-j)%N==s)/N)**2 for s in range(N))
            assert t1==t2
print('PASS exact lag-two memory count and W A J, all root paths:',cases)
print('PASS exact normalized two-time Parseval for every m=2..4, h=1..m-1')
pairs=0
for m in range(2,13):
    for r in range(1,m):
        for a,b in it.permutations(range(m),2):
            c=Counter()
            for i,z in [(a,1),((a+r)%m,-1),(b,-1),((b+r)%m,1)]:c[i]+=z
            nonzero=[x for x in c.values() if x]
            assert len(nonzero)>=2 and all(abs(x)<=2 for x in nonzero)
            pairs+=1
print('PASS exceptional rotation collision nontrivial unit equation:',pairs)
cases=0
for m in range(1,51):
    for h in range(1,m+1):
        for n in range(m+1):
            assert sum((-1)**(k-h)*comb(k-1,h-1)*comb(n,k) for k in range(h,n+1))==int(n>=h)
            cases+=1
print('PASS exact threshold inclusion coefficients:',cases)
