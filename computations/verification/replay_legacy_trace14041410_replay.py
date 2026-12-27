if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations, product
from collections import Counter, defaultdict
from math import factorial, prod
import sympy as S
# exact finite chronological graph factor-count guard for all rooted positional cycles
cases=Counter()
for m in range(3,10):
    sig=[(j+1)%m for j in range(m)]
    source={tuple(sorted((j,sig[j]))) for j in range(m)}
    for perm in permutations(range(1,m)):
        cycle=(0,)+perm
        target={tuple(sorted((cycle[j],cycle[(j+1)%m]))) for j in range(m)}
        p=len(target&source); edges=source|target
        assert len(edges)==2*m-p
        emerging=Counter();merged=0
        for j in range(1,m):
            e=min(i for i in range(j) if (i,j) in edges)
            if (e,j) in target&source: merged+=1
            else: emerging[e]+=1
        f=sum(v>0 for v in emerging.values())
        assert sum(emerging.values())==m-1-merged
        assert 3*(f+2)>=m+4-p
        if p==0: assert merged==0 and 3*(f+2)>=m+4
        cases['all']+=1
        if p==0:cases['fully changed']+=1
print('finite graph generation counts',dict(cases))
# fractional partition on exact words; all roots included
count=0
for n,m in [(2,3),(2,4),(3,4),(2,5)]:
 for w in product(range(n),repeat=m):
    h=Counter(w); denom=prod(factorial(v) for v in h.values())
    targets=Counter(tuple(w[i] for i in f) for f in permutations(range(m)))
    assert all(v==denom for v in targets.values())
    assert len(targets)*denom==factorial(m)
    count+=len(targets)
print('rooted fractional partition',count)
t=S.symbols('t',real=True)
f=S.Integer(1)
for i in range(1,15):
    assert S.integrate(f,(t,0,1))==S.Rational(1,factorial(i))
    f=S.integrate(f,(t,0,t))
# derive actual C_s independently and square-free in F101, isolated Hessian determinant
x=S.symbols('x');I=S.I
co=lambda j:(x**j+x**(-j))/2
r=(1-co(7))*(1+co(1));a=co(7)+r/10+r*(x-x**-1)/(200*I)-S.Rational(1,10)
b=(1+co(7))*(1-co(1))/100
for sg in [-1,1]:
    p=S.Poly(S.expand(x**10*S.diff(a+sg*b,x)),x,extension=I)
    bp=S.Poly(S.expand(x**8*b),x,extension=I)
    assert S.gcd(p,bp).monic().as_expr()==x*x-1
    q=p.exquo(S.Poly(x*x-1,x,extension=I)).monic()
    coeff=[]
    for v in q.all_coeffs():
        vv=S.expand(v.subs(I,10))
        coeff.append(int(S.numer(vv))*pow(int(S.denom(vv)),-1,101)%101)
    qmod=S.Poly.from_list(coeff,x,modulus=101)
    assert qmod.degree()==16 and S.gcd(qmod,qmod.diff()).degree()==0
    assert qmod.eval(1)!=0 and qmod.eval(-1)!=0
    print('isolated critical nondegeneracy',sg,'gcd=1, C(±1)=',int(qmod.eval(1))%101,int(qmod.eval(-1))%101)
# elementary union bound for noncommuting symmetric positive contractions
R=S.Matrix([[F(3,5),F(-4,5)],[F(4,5),F(3,5)]])
I2=S.eye(2); count=0
for vals in product([F(0),F(1,2),F(1)],repeat=4):
    P= S.diag(*vals[:2]); Q=R*S.diag(*vals[2:])*R.T
    for v in [S.Matrix([1,0]),S.Matrix([0,1]),S.Matrix([F(3,5),F(4,5)])]:
       y=Q*P*v; ell=1-(y.T*y)[0]; ss=(v.T*(2*I2-P-Q)*v)[0]
       assert 0<=ell<=4*ss
       count+=1
print('positive noncommutative union',count)
# exact finite averaging difference and projection trace geometry
G=S.Matrix([[1,F(1,2)],[F(1,2),2]])
for L in range(2,15):
    gs=[R**j*G*(R.T)**j for j in range(L)]
    avg=sum(gs,S.zeros(2))/L
    B=sum([(L-1-j)*gs[j] for j in range(L-1)],S.zeros(2))/L
    assert B-R*B*R.T==G-avg
E=S.diag(1,0)
assert S.trace((R*E*R.T-E)**2)==2*S.trace(E*R.T*(I2-E)*R*E)
print('cohomological finite average and projection identity',13)
