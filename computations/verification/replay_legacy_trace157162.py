if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from itertools import product,combinations_with_replacement
from fractions import Fraction as F
from math import factorial,gcd
from collections import deque, Counter
import sympy as S
# Exact Fourier differentiation normalization, abstract symbolic polynomial.
t=S.Symbol('t', real=True); q=S.Symbol('q', real=True)
assert S.simplify(4*S.pi*S.I*q - (-S.I/S.pi)*(-4*S.pi**2*q))==0
# Orbit character phase invariance and oddness, compare group-ring coefficients before cyclotomic specialization
cases=0
for m in (3,4):
 H=S.Matrix(m,m,lambda i,j:6*(i==j)-(j==(i+1)%m)-(j==(i-1)%m))
 D=int(H.det()); X=H.adjugate(); assert H*X==D*S.eye(m)
 generators=[tuple(int(X[i,j])%D for i in range(m)) for j in range(m)]
 zero=(0,)*m; reps={zero:zero}; queue=deque([zero])
 while queue:
    x=queue.popleft(); n=reps[x]
    for j,g in enumerate(generators):
        y=tuple((a+b)%D for a,b in zip(x,g))
        if y not in reps:
            reps[y]=tuple(v+(i==j) for i,v in enumerate(n));queue.append(y)
 assert len(reps)==D
 A={x:2*sum(a*b for a,b in zip(x,n))%D for x,n in reps.items()}
 # Gauss orbit coefficient represented by exact residue histogram.
 def hist(s,xi):return Counter((s*A[x]-sum(a*b for a,b in zip(reps[x],xi)))%D for x in reps)
 # exhaustive m3; structured sample m4
 xis=list(reps) if m==3 else list(reps)[::17]
 for s in (1,5,-1,-5):
    if gcd(s,D)!=1:continue
    for xi in xis:
        c=hist(s,xi);rot=xi[1:]+xi[:1];ref=xi[::-1];neg=tuple(-a%D for a in xi)
        assert c==hist(s,rot)==hist(s,ref)==hist(s,neg)
        assert hist(-s,xi)==Counter({-r%D:v for r,v in c.items()})
        cases+=1
 print('orbit phase modulus',m,D,'sample count',len(xis))
print('exact orbit group-ring phase controls',cases)
# Exact centered Gaussian tilted moment formulas via formal series in a,b:
# E exp(i z X)=exp(-variance z²/2); divided first and second derivatives.
z,v=S.symbols('z v', real=True)
f=S.exp(-v*z*z/2)
assert S.simplify(S.diff(f,z)/(S.I*f)-S.I*v*z)==0
assert S.simplify(-S.diff(f,z,2)/f-(v-v*v*z*z))==0
# Full-band Parseval expressed by exact cyclic autocorrelation and root sum.
# Sum all nonzero frequencies polynomial over zeta; zero modes cancel,
# half-spectrum is precisely half p*norm due conjugacy.
checks=0
for p,m in [(3,3),(5,3),(7,3),(11,2),(13,2)]:
 occs=[tuple(Counter(w)[i] for i in range(p)) for w in combinations_with_replacement(range(p),m)]
 diffs={tuple(a-b for a,b in zip(x,y)) for x in occs for y in occs if x!=y}
 for d in diffs:
    ac=[sum(d[i]*d[(i+j)%p] for i in range(p)) for j in range(p)]
    assert sum(d)==sum(ac)==0
    assert ac[0]>=2
    # summing characters e(kj/p) over k≠0 gives p−1 at j=0, −1 else
    assert F((p-1)*ac[0]-sum(ac[1:]),2)==F(p*ac[0],2)>=p
    checks+=1
 print('Parseval occupation differences',p,m,len(diffs))
print('exact Parseval controls',checks)
# Alternating series J0(1), J0(2), J1(2) and certified e^(-0.2676).
def j0tr(x,n):return sum(((-1)**k)*(x*x/4)**k/F(factorial(k)**2) for k in range(n+1))
def j1tr(x,n):return sum(((-1)**k)*(x/2)**(2*k+1)/F(factorial(k)*factorial(k+1)) for k in range(n+1))
def etr(x,n):return sum((-x)**k/F(factorial(k)) for k in range(n+1))
b=F(2676,10000)
upper=j0tr(F(1),8);low=etr(b,9)
assert 0<upper<low
a=j0tr(F(2),8); c=j1tr(F(2),8)
assert j0tr(F(2),9)>0 and j1tr(F(2),9)>0
assert a*a+c*c<low*low
# For x<=1: J0(x)<=1−x²/4+x⁴/64 <=1−x²/5 <=exp(-x²/5).
assert F(1,4)-F(1,64)>F(1,5)
print('J0(1) upper',upper,'exp(-0.2676) lower',low)
print('J0(2)^2+J1(2)^2 upper',a*a+c*c)
# β formula x=0 edge, all other parameter regime logic captured analytically.
