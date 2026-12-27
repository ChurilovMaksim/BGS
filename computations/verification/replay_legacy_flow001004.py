#!/usr/bin/env python3
"""Independent exact rational algebra controls for FLOW-001–004.
No imports of production verifiers, floating eigenvalues or simulations.
The Wick contraction replay exercises repeated and antipodal spectra.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from itertools import product
from dataclasses import dataclass
from collections import defaultdict
from math import factorial
def check(ok, label):
    if not ok:raise AssertionError(label)
@dataclass(frozen=True)
class Q:
    a:F
    b:F=F(0)
    def __post_init__(self):
        object.__setattr__(self,'a',F(self.a));object.__setattr__(self,'b',F(self.b))
    def __add__(x,y):
        y=cast(y);return Q(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return Q(-x.a,-x.b)
    def __sub__(x,y):return x+-cast(y)
    def __rsub__(x,y):return cast(y)+-x
    def __mul__(x,y):
        y=cast(y);return Q(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def conj(x):return Q(x.a,-x.b)
    def sq(x):return x.a*x.a+x.b*x.b
    def __truediv__(x,y):
        y=cast(y);return x*y.conj()*Q(1/y.sq())
    def __pow__(x,n):
        if n<0:return (Q(1)/x)**(-n)
        a=Q(1)
        while n:
            if n%2:a*=x
            x*=x;n//=2
        return a
def cast(y):return y if isinstance(y,Q) else Q(y)
I=Q(0,1);Z=Q(0);O=Q(1)
# Noncommutative series W=e^{-itG}e^{it(G-B)}e^{itB}: exact coefficients.
def ncprod(p,q):
    r=defaultdict(lambda:Z)
    for u,x in p.items():
        for v,y in q.items():
            if len(u)+len(v)<=3:r[u+v]+=x*y
    return dict(r)
def ncexp(h):
    t={():O};r=dict(t)
    for n in range(1,4):
        t=ncprod(t,h)
        for w,x in t.items():r[w]=x/factorial(n)
    return r
W=ncprod(ncprod(ncexp({('G',):-I}),ncexp({('G',):I,('B',):-I})),ncexp({('B',):I}))
check({w:x for w,x in W.items() if len(w)==1 and x!=Z}=={},'linear cancellation')
check({w:x for w,x in W.items() if len(w)==2 and x!=Z}=={('G','B'):Q(F(-1,2)),('B','G'):Q(F(1,2))},'second order commutator')
print('FLOW001 exact noncommutative Taylor terms through order 2')
def rational_unit(a,b):return Q(F(a*a-b*b,a*a+b*b),F(2*a*b,a*a+b*b))
p=[rational_unit(1,0),rational_unit(1,1),rational_unit(2,1),rational_unit(3,-2),rational_unit(7,1)]
# sin-curvature cancellation for distinct phases.
for z,w in product(p,repeat=2):
    if z==w:continue
    d=z/w
    lhs=Q((1-d).sq())*I*(d+1)/(d-1)
    check(lhs==Q(2*d.b),'sine curvature')
print('FLOW002 exact sine curvature on 20 ordered rational phase pairs')
# Hhat=sqrt(2)H=i[G,UGU*]. Wick two cross contractions computed from raw indices.
def cov_entry(a,b,n):
    return F(1,n) if a==(b[1],b[0]) else F(0)
def coeff(z,j,k,l):return I*(z[l]/z[k]-z[j]/z[l])
tests=[p[:2],p[:3],p[:4],p[:5], [O,O,-O,-O],[O,O,p[2]], [O,-O], [O,O,O]]
tensor_cases=0
for z in tests:
    n=len(z);m1=sum(z,Z)/n;m2=sum((x*x for x in z),Z)/n
    # Unscaled Hhat mean, then divided covariance scaled by 1/2.
    for j,k in product(range(n),repeat=2):
        mu=sum((coeff(z,j,k,l)*cov_entry((j,l),(l,k),n) for l in range(n)),Z)
        target=I*(m1/z[j]-m1.conj()*z[j]) if j==k else Z
        check(mu==target,'Wick mean')
    def v(j,k):return (1-(m2/(z[j]*z[k])).a)/n
    def Sigma(j,k):
        return (v(j,j) if j==k else 0)-F(2,n*n)*(z[j]/z[k]).b**2
    for j,k,a,b in product(range(n),repeat=4):
        cross=Z
        for l,h in product(range(n),repeat=2):
            one=cov_entry((j,l),(a,h),n)*cov_entry((l,k),(h,b),n)
            two=cov_entry((j,l),(h,b),n)*cov_entry((l,k),(a,h),n)
            cross+=coeff(z,j,k,l)*coeff(z,a,b,h)*(one+two)
        pred=Q(v(j,k) if j==b and k==a else 0)
        if j==k and a==b:pred-=Q(F(2,n*n)*(z[j]/z[a]).b**2)
        check(cross/2==pred,'complete Wick covariance')
        tensor_cases+=1
    check(all(sum(Sigma(j,k) for k in range(n))==0 for j in range(n)),'traceless covariance')
    check(sum(Sigma(j,j) for j in range(n))==1-m2.sq(),'radial trace')
    # Direct matrix polynomial Hessian generator: count two differentiated factors
    # in Tr[(exp(isX)U)^k], with cyclic trace normalization.
    def Lp(k):
        return -Q(F(k,2))*sum((Q(v(j,l))*(z[l]**r)*(z[j]**(k-r))
                               for r in range(k) for j,l in product(range(n),repeat=2)),Z)
    p1=sum(z,Z);p2=sum((x**2 for x in z),Z);p3=sum((x**3 for x in z),Z);p4=sum((x**4 for x in z),Z)
    exp1=-p1/2+p2*p1.conj()/(4*n)+Q(p2.sq())*p1/(4*n*n)
    exp2=-p2/2-p1*p1/n+(p2*Q(p1.sq())+p2.conj()*(p1*p3+p2*p2))/(2*n*n)
    check(Lp(1)==exp1 and Lp(2)==exp2,'exact low trace drifts')
    gamma=4*sum((Q(Sigma(j,k))*z[j]**2*z[k].conj()**2 for j,k in product(range(n),repeat=2)),Z)
    check(gamma==Q(6-F(8,n*n)*p2.sq()+F(2,n*n)*p4.sq()),'Gamma p2')
    # Algebraic row residual bound pre-square-root: N*Delta^2 diag ≤ 2|m2|²/N+2/N².
    for j in range(n):
        row=[Sigma(j,k)-F(j==k,n)+F(1,n*n) for k in range(n)]
        check(n*sum(x*x for x in row)<=F(2,n)*m2.sq()+F(2,n*n),'radial row residual bound')
    check((2*(p1.conj()*exp1).a)<=0,'low first trace energy')
    check(2*(p2.conj()*exp2).a<=3*p1.sq()+p2.sq(),'low second trace energy')
print('FLOW003 exact full Wick covariance:',tensor_cases,'entries across',len(tests),'configurations')
print('FLOW003/004 exact low trace drifts, radial trace, carré du champ and residual row bounds')
# Independent Haar Laurent integration by permutation pairs (Vandermonde times conjugate).
# A monomial z^e integral equals 1/N! signed permutation pair count with e+a-b=0.
from itertools import permutations
n=4
perm=list(permutations(range(n)))
def sgn(v):return (-1)**sum(v[j]>v[k] for j in range(n) for k in range(j+1,n))
haar=defaultdict(int)
for a,b in product(perm,repeat=2):haar[tuple(b[i]-a[i] for i in range(n))]+=sgn(a)*sgn(b)
def moment(positive,negative):
    val=0
    for idx in product(range(n),repeat=len(positive)+len(negative)):
        e=[0]*n
        for k,x in zip(idx,positive):e[k]+=x
        for k,x in zip(idx[len(positive):],negative):e[k]-=x
        val+=haar[tuple(e)]
    return F(val,factorial(n))
got=[moment([2],[2]),moment([2,2],[2,2]),moment([4],[4]),moment([2,1],[2,1]),moment([1,1],[2]),moment([1,3],[2,2])]
check(got==[2,8,4,2,0,0],'U(4) exact Haar moments')
check(6-got[0]+F(1,n*n)*(got[3]+got[5]+got[1]-8*got[0]+2*got[2])==4+F(2,n*n),'Haar defect')
print('FLOW003 independent permutation-pair Haar integral U(4): defect 33/8')
# FLOW004 low-trace Gronwall constants, integration and Markov threshold algebra.
# Pointwise scalar residual sqrt estimate verified algebraically on rational sample;
# the universal difference factor b^2(s-b)^2 subtracted from (s^2-b^2)^2 is
# s(s+2b)(s-b)^2 >=0 (Lean draft).
for s,b in product([F(0),F(1,10),F(1,2),F(1),F(2)],repeat=2):
    if b>0:check((s*s-b*b)**2-b*b*(s-b)**2==s*(s+2*b)*(s-b)**2>=0,'scalar root difference')
# Stopping exponent (K/(4 sqrt2))²/(2*12t)=K²/(768t);
# moment loss (2p−1)!! ≤ (2p)^p for 1≤p≤100.
for k in range(1,101):
    x=1
    for j in range(1,k+1):x*=2*j-1
    check(x<=(2*k)**k,'moment Markov loss')
print('FLOW004 exact elementary root and moment constants (finite controls only)')
