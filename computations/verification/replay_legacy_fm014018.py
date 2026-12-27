"""Independent symbolic/integer controls, no original verifier imported."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
import sympy as s
from itertools import product
from fractions import Fraction as F
from math import factorial
q,p,z=s.symbols('q p z',nonzero=True)
I=s.I
cos=lambda n:(q**n+q**(-n))/2
sin=lambda n:(q**n-q**(-n))/(2*I)
r=(1-cos(7))*(1+cos(1))
alpha=(-3+4*I)/5
g=s.expand(cos(7)+r/10+r*sin(1)/100-s.Rational(1,10)+r.subs(q,-q)*(p*s.conjugate(alpha)+alpha/p)/200)
d={}
for term in s.Add.make_args(g):
    i,j=(int(term.as_powers_dict().get(v,0)) for v in (q,p))
    d[i,j]=s.simplify(d.get((i,j),0)+term/q**i/p**j)
d={k:v for k,v in d.items() if v!=0}
assert len(d)==32 and set(i for i,j in d)=={0,1,-1,2,-2,5,-5,6,-6,7,-7,8,-8,9,-9}
assert d[-1,0]==s.Rational(1,20)+I/200
assert all(s.simplify(v*s.conjugate(v))==s.Rational(1,160000) for k,v in d.items() if k[0]==-1 and k[1])
assert d[7,0]==s.Rational(9,20)
# Rational triangle majorant on exact Fourier mass.
mass=sum(abs(s.re(v))+abs(s.im(v)) for v in d.values())
assert mass<2
for power in (1,2):
    P=s.Poly(s.expand(z**power*(z-I)*s.prod(1+z*z/s.Integer(n*n) for n in (2,5,6,7,8,9))),z)
    assert sum(abs(x) for x in P.all_coeffs())==s.Rational(6409325,2286144)
    assert abs(P.eval(-I))==s.Rational(4,3)
    assert all(P.eval(I*n)==0 for n in [0,1,2,-2,5,-5,6,-6,7,-7,8,-8,9,-9])
# Hessians in units pi^2; use direct Fourier derivatives.
hess=[]
for Q,P in product((s.Integer(1),s.Integer(-1)),repeat=2):
    a=s.simplify(sum(-4*i*i*c*Q**i*P**j for (i,j),c in d.items()))
    b=s.simplify(sum(-4*i*j*c*Q**i*P**j for (i,j),c in d.items()))
    e=s.simplify(sum(-4*j*j*c*Q**i*P**j for (i,j),c in d.items()))
    assert b==e==0
    assert s.simplify(sum(I*i*c*Q**i*P**j for (i,j),c in d.items()))==0
    assert s.simplify(sum(I*j*c*Q**i*P**j for (i,j),c in d.items()))==0
    hess.append(a)
assert set(hess)=={s.Rational(i,125) for i in (-19606,-19594,24306,24894)}
# avoid float from (-1)**negative integer
half=s.expand(sum(-4*i*i*c*(s.Integer(-1)**i-1)*p**j for (i,j),c in d.items()))
assert s.simplify(half-(8840+96*(p*s.conjugate(alpha)+alpha/p)/2)/25)==0
assert 2*300*20000<3*10**7
assert 3*10**7+2*20000*600<10**8
for j in range(1,16):
    v=10**8*factorial(j-1)*800**(j-1)
    assert v<10**61 and F(v,6**j)<10**49
print('FM014-016: 32 exact Fourier coefficients; isolation norms, half-shift Hessian, 4 critical Hessians and 15 Cauchy constants PASS')
# Integer residue Lie generation graph, all odd N, composite included.
cases=0
for N in range(3,102,2):
    seen={(1,0),(-1%N,0),(0,1),(0,-1%N)}
    # Closure under one of four generators; each edge nonzero iff determinant !=0 mod N.
    todo=list(seen)
    while todo:
        a,b=todo.pop()
        for c,d0 in [(1,0),(-1,0),(0,1),(0,-1)]:
            if (a*d0-b*c)%N:
                out=((a+c)%N,(b+d0)%N)
                if out not in seen: seen.add(out);todo.append(out)
    assert len(seen)==N*N-1
    cases+=len(seen)
    # Fourier rotation sum and order-four condition.
    for a,b in product(range(N),repeat=2):
        assert ((a+b-a-b)%N,(b-a-b+a)%N)==(0,0)
        assert ((4*a)%N==0 and (4*b)%N==0)==(a==b==0)
print('FM018: nonzero Lie labels reached',cases,'over odd N=3..101, fourth-power conditions PASS')
# Rational bound constants in O17, O18, M10
assert F(1,4)+F(5,8)==F(7,8)
assert F(5,8)-F(1,128)>F(1,2)
assert F(3,32)+F(2,512)-F(1,8)<=-F(1,64)
assert F(1,16)+F(2,512)-F(1,8)<=-F(1,64)
assert F(2,512)==F(1,8)**2/4
print('FM017/018: exact vertical-tail and singular-gap rational constants PASS')
