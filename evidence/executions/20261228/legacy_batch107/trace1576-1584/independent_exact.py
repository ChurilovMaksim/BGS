"""Small, exact guards for historical TRACE1576-1584; no native long-clock computation."""
if not __debug__:
    raise RuntimeError("assertions required")
from fractions import Fraction as F
import itertools
import sympy as s
# Modular dual pairing and exact backward recovery, in composite odd modulus 9.
A=((3,4),(2,3)); B=((3,-4),(-2,3))
def mv(M,x,n): return tuple(sum(M[i][j]*x[j] for j in range(2))%n for i in range(2))
def om(x,y,n): return (x[0]*y[1]-x[1]*y[0])%n
n=9; labels=list(itertools.product(range(n),repeat=2))
for a in labels:
    for l in labels: assert om(mv(B,a,n),l,n)==om(a,mv(A,l,n),n)
outs=set()
for a,b in itertools.product(labels,repeat=2):
    z=tuple((x-y)%n for x,y in zip(mv(B,b,n),a))
    assert tuple((x-y)%n for x,y in zip(mv(B,b,n),z))==a
    outs.add((b,z))
assert len(outs)==n**4
print("composite exact pairing and bijection",n**4)
# Separately check the polynomial norm controlling stable/unstable projections.
count=0
for x,y in itertools.product(range(-30,31),repeat=2):
    if (x,y)!=(0,0):
        assert x*x-2*y*y!=0;count+=1
print("quadratic norm cases",count)
# Exact fixed-action residues, including non-target doubled harmonics, n beyond K.
cases=0
for d in range(1,1001):
    k=1; power=41
    while power<=d: k+=1;power*=41
    q=3*power
    p={pow(41,j,q) for j in range(k)}
    signed=p|{(-x)%q for x in p}
    assert len(signed)==2*k
    for j in range(k+7):
        r=pow(41,j,q)
        assert (2*r)%q not in signed|{0}
        if j>=k: assert r not in signed|{0}
        cases+=1
print("fixed action residue guards",cases)
# Endpoint Gram directional lower bound, independently exact trig simplification.
bs=[s.Rational(3,8),s.Rational(5,12),s.Rational(7,12),s.Rational(5,8)]
vs=[s.Matrix([s.cos(2*s.pi*b),s.sin(2*s.pi*b)]) for b in bs]
for i,j in itertools.combinations(range(4),2):
    assert s.simplify(s.det(s.Matrix.hstack(vs[i],vs[j])))!=0
for omit in range(4):
    gram=sum((v*v.T for i,v in enumerate(vs) if i!=omit),s.zeros(2))
    assert gram.trace()==3 and gram.det()>0
print("endpoint directions 6 independent pairs, 4 positive Grams")
# Inclusive pair contribution mixture plateau and strictness at >5/4.
t=s.symbols('t')
def value(m):
    result=0
    for a,b,w in [(F(5,4),F(3,2),16*(4*t-5)**2),(F(3,2),F(7,4),16*(7-4*t)**2)]:
        if m<=a: result+=s.integrate(w*m,(t,a,b))
        elif m>=b: result+=s.integrate(w*t,(t,a,b))
        else: result+=s.integrate(w*t,(t,a,m))+s.integrate(w*m,(t,m,b))
    return s.simplify(result)
assert value(F(1))==F(8,3)
assert (value(F(7,8))+value(F(9,8)))/2==F(8,3)
assert (value(F(1,4))+value(F(7,4)))/2<F(8,3)
print("exact mixture",value(F(1)),(value(F(1,4))+value(F(7,4)))/2)
# Uniform potential derivative first variation zero and nonzero tilt response.
x,b=s.symbols('x b',real=True)
assert s.integrate(x*(1+b*x)/2,(x,-1,1))==b/3
print("tilt variation b/3")
