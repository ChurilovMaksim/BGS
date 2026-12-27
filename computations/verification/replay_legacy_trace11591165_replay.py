if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import comb
import sympy as s
# Independent extremal derivative checks, exact in Q(sqrt3)
p,r=s.symbols('p r'); A=2+r
q=(1-2*p)/(2-A*p)
G1=p*p+q*q+(1-p-q)**2
target=-(104+60*r)*(p*p+(-8+4*r)*p+2-r)*(p*p+(-s.Rational(5,2)+r)*p+14-8*r)/(2-A*p)**3
num=s.together(s.diff(G1,p)-target).as_numer_denom()[0]
assert s.rem(s.Poly(num,r),s.Poly(r*r-3,r)).as_expr()==0
ps=2*r-3
assert s.rem(s.Poly(s.together(G1.subs(p,ps)-(35-20*r)).as_numer_denom()[0],r),s.Poly(r*r-3,r)).as_expr()==0
d=s.symbols('d',real=True)
assert s.integrate(12*(12*d-5)**2,(d,s.Rational(5,12),s.Rational(43,100)))+s.integrate(s.Rational(64,3)*(7-16*d)**2,(d,s.Rational(43,100),s.Rational(7,16)))==s.Rational(4,1875)
print("exact extremal derivative and seven-cycle integral")
# Translated-bin taper independently count integer shift family for circle length divisible by L.
cnt=0
for N in (24,36,60):
    for D in range(1,N//3+1):
        if N%D:continue
        for x,y in product(range(N),repeat=2):
            d=min((x-y)%N,(y-x)%N)
            same=sum(((x-sh)%N)//D==((y-sh)%N)//D for sh in range(D))
            assert same==max(D-d,0)
            cnt+=1
print("translated-bin controls",cnt)
# Exact half-root via modular binary powers; raw phase corner ±7/8 identity
def mm(A,B,n):
    return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%n for i in range(2) for j in range(2))
def mp(A,k,n):
    R=(1,0,0,1)
    while k:
        if k&1:R=mm(R,A,n)
        A=mm(A,A,n);k>>=1
    return R
for n in range(1,13):
    N=41**n; T=5*N//41; R=mp((3,2,4,3),(T+1)//2,N)
    k=R[1];assert R==tuple(k*x%N for x in (2,1,2,2))
    assert 2*k*k%N==1
    h=pow(2,-1,N)
    f=lambda x,y:-(3*x*x-2*x*y+3*y*y)*pow(8,-1,N)%N
    assert (f(-h,h+1)-f(-h,h))%N==(-7*pow(8,-1,N))%N
    assert (f(-h-1,h)-f(-h,h))%N==(-7*pow(8,-1,N))%N
print("12 independent half roots and exact corner exponents")
# Short-shift minimum over raw support at first level and large N
cnt=0
for N in (41,1681,68921):
    for a,b in product(range(-9,10),(-1,0,1)):
        c=(4*a+3*b)%N; v=2 if b==-1 else 0
        if c:
            assert 3*c+4*v>=9
            assert (3*c+4*v==9)==((a,b)==(0,1))
        cnt+=1
print("consecutive support valuations",cnt)
# Rational unit-circle values ±1, ±i approximate character identity via Gaussian integer exact arithmetic
# Compute Fourier coefficient triple relation in Z/4 using integer Gaussian arithmetic via sympy.
cnt=0
roots=[1,s.I,-1,-s.I]
for exps in product(range(4),repeat=4):
    vals=[roots[k] for k in exps]
    rhat=[s.expand(sum(vals[a]*roots[(-k*a)%4] for a in range(4))/4) for k in range(4)]
    lhs=s.expand(sum(vals[a]*vals[b]*s.conjugate(vals[(a+b)%4]) for a,b in product(range(4),repeat=2))/16)
    rhs=s.expand(sum(v*s.conjugate(v)*v for v in rhat))
    assert s.simplify(lhs-rhs)==0
    Delta2=s.simplify(2-2*s.re(lhs))
    assert min(s.simplify(2-2*s.re(v)) for v in rhat)<=Delta2
    cnt+=1
print("finite character Fourier and best-character inequality",cnt)
# Exact wrap identity checked on domain pairs (index algebra independent of phase)
cnt=0
for L in range(2,100):
    for a,b in product(range(L),repeat=2):
        if a+b>=L:
            c=a+b-L
            assert 0<=L-a<=L and 0<=c<L and c+L-a==b
            cnt+=1
print("wrapped triangle identities",cnt)
