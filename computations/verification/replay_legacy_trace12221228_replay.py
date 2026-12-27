if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import factorial
import sympy as s
# Independent partial fractions and antisymmetric seam on rational complex unit circle.
z,t=s.symbols('z t'); I=s.I
lam=[s.Integer(1),-s.Integer(1),I,(3+4*I)/5,(5-12*I)/13]
N=len(lam); c=s.Poly(s.prod(1-v*z for v in lam),z); coeff=[s.expand(c.nth(j)) for j in range(N+1)]
a=[s.conjugate(v) for v in lam]; b=[s.simplify(-v/c.diff().eval(u)) for v,u in zip(lam,a)]
for j in range(N): assert s.simplify(s.conjugate(b[j])+coeff[N]*a[j]**N*b[j])==0
for p in range(N,2*N+5):
    A=[s.simplify(sum(bi*vi**p*sum(coeff[k]*ai**k for k in range(r+1)) for bi,vi,ai in zip(b,lam,a))) for r in range(N+1)]
    seam=s.simplify(sum(r*(N-r)*(A[r]*s.conjugate(A[N-r])-A[r-1]*s.conjugate(A[N-r-1])) for r in range(1,N)))
    sn=lambda u,v:sum(r*(N-r)*coeff[r]*coeff[k]*(u**r*v**k-u**k*v**r) for r in range(1,N) for k in range(r))
    rhs=s.simplify(sum(b[i]*b[j]*(lam[i]/lam[j])**p*sn(a[i],a[j]) for i in range(N) for j in range(N)))
    assert s.simplify(seam-rhs)==0
print('Exact nontrivial rational unitary antisymmetric seam:',N+5,'clocks')
# Universal occupation identity, prefix PSD exact. For arbitrary p, R-1 divided d_s coefficient I_p.
def occupations(p,m=1):
    if p==0:
        yield {}; return
    for n in range(p//m+1):
        if m*n==p: yield {m:n}; continue
        if m>=p: continue
        for k in occupations(p-m*n,m+1): yield {m:n,**k}
for p in range(1,12):
    J=s.zeros(p); W=s.zeros(p); B=s.zeros(p)
    for k in occupations(p):
        Fpoly=s.div(s.Poly(s.prod((1-t**m)**n for m,n in k.items()),t),s.Poly(1-t,t)); assert Fpoly[1].is_zero
        psi=s.Matrix([Fpoly[0].nth(j) for j in range(p)]); c=s.prod(s.Rational(1,m**n*factorial(n)) for m,n in k.items()); J += c*psi*psi.T
        wt=s.prod((1-s.Rational(1,4)**m)**n for m,n in k.items()); W += c*wt*psi*psi.T; B += c/wt*psi*psi.T
    assert J==s.eye(p)
    for j in range(p): assert W[j,j]*B[j,j]>=1
print('Exact Cauchy occupation/frame and inverse tilts: p=1..11')
# Raw box shifted identity count, pressure factors independent of shift arithmetic.
checks=0
for N in range(1,10):
 for m in range(N,2*N+5):
  for a in range(m+2):
   for u in range(N+2):
    for v in range(N+2):
     k=sum(u+j<N and v+j<N for j in range(max(0,m-a)))
     assert k==min(max(0,m-a),max(0,N-max(u,v)))
     checks+=1
print('Exact shifted raw-box counts',checks)
# Gaussian constants and rational omitted-Schur bounds
assert F(1,8)>F(35,100)**2
assert F(35,100)**2/4>F(3,100)
assert 4*F(51,100)**2/(1-F(42,100)**2)<F(127,100)
assert F(2601,10000)/(1-F(1764,10000))**2<F(384,1000)
assert F(384,1000)/F(739,1000)<F(53,100)
assert (1-F(1,1)/(1+F(1,50)))/4>F(4,1000)
assert 2-8*F(31481,100000)/F(130506,100000)>F(7,100)
# Exact two-jet tower cancellation.
k=(41,-1682,41); assert sum(kj*41**j for j,kj in enumerate(k))==sum(F(kj,41**j) for j,kj in enumerate(k))==0
print('Gaussian rational margins and triple charge cancellation PASS')
