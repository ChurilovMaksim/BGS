if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import comb,factorial,gcd
from itertools import product
import sympy as sp
# Exact independent normalizer support arithmetic, trace multiplicities, geometric color and Chebyshev margin.
C=sp.Matrix([[3,2],[4,3]]);u=sp.Matrix([9,0]);assert C**5-sp.eye(2)==41*sp.Matrix([[82,58],[116,82]])
assert sp.det(sp.Matrix.hstack(u,C*u))==324
assert {(a,b) for a in range(-9,10) for b in (-1,0,1) if (2*a*a-b*b-162)%41==0}=={(9,0),(-9,0)}
for j in range(1,5):assert int((C**j-sp.eye(2)).det())%41
def modv(v):return tuple(int(x)%41 for x in v)
seen=set();orbits=[];T=C.inv().T
for ab in product(range(41),repeat=2):
 if ab in seen:continue
 O=set();w=ab
 while w not in O:O.add(w);w=modv(T*sp.Matrix(w))
 seen|=O;orbits.append(O)
assert len(orbits)==337 and sum(len(o)==5 for o in orbits)==336
assert all(o!={((-a)%41,(-b)%41) for a,b in o} for o in orbits if len(o)==5)
L=sp.Matrix([[3,-4],[-2,3]]);counts={}
for i,j in product(range(4),range(8)):
 v=(L**2-sp.eye(2))*sp.Matrix([Q(i,4),Q(j,8)]);color=tuple(int(x)%2 for x in v);assert color==(j%2,i%2);counts[color]=counts.get(color,0)+1
assert set(counts.values())=={8};assert 41-Q(41**2*(41**2-1),3*50000)>20
# Exact entropic moment union bound combinatorics and sharp canonical tent weight integrals.
x=sp.symbols('x');w1=16*(1-4*(sp.Rational(3,2)-x))**2;w2=16*(1-4*(x-sp.Rational(3,2)))**2
assert sp.integrate(w1,(x,sp.Rational(5,4),sp.Rational(3,2)))+sp.integrate(w2,(x,sp.Rational(3,2),sp.Rational(7,4)))==sp.Rational(8,3)
assert sp.integrate(x*w1,(x,sp.Rational(5,4),sp.Rational(3,2)))+sp.integrate(x*w2,(x,sp.Rational(3,2),sp.Rational(7,4)))==4
for k in range(1,101):
 a=[Q(k+1-j,k+1) for j in range(k+1)]+[Q(0)];S=sum(a);assert S==Q(k+2,2)
 assert sum(v*v for v in a)/S**2==Q(2*(2*k+3),3*(k+1)*(k+2))
 assert sum((j+1)*(a[j]-a[j+1])**2 for j in range(k+1))/S**2==Q(2,(k+1)*(k+2))
 assert sum(Q(1,i+1) for j in range(k+1) for i in range(j,k+1))==k+1
# Exact Fourier Laurent polynomial diagonal cube via formal rational plus imaginary coefficient.
x=sp.symbols('z');C1=(x+x**-1)/2;C7=(x**7+x**-7)/2;S1=(x-x**-1)/(2*sp.I);r=(1-C7)*(1+C1);d=C7+r/10+r*S1/100-sp.Rational(1,10)
assert sp.expand(d**3).coeff(x,0)==-sp.Rational(273,20000)
assert Q(6)*Q(1,50)**2*Q(77,50)<Q(273,20000)
# Independent dual-number recurrence for q-half residue polynomial and derivative.
p=41
# polynomial over F41 as lists, dual (η^0,η^1), with independent u derivative as second pair.
def add(a,b):return tuple((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b))))
def trim(a):
 a=[v%p for v in a]
 while len(a)>1 and a[-1]==0:a.pop()
 return tuple(a)
def plus(a,b):return trim(add(a,b))
def mul(a,b):
 o=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):o[i+j]+=x*y
 return trim(o)
def neg(a):return trim(tuple(-x for x in a))
def dp(a,b):return (plus(a[0],b[0]),plus(a[1],b[1]))
def dm(a,b):return (mul(a[0],b[0]),plus(mul(a[0],b[1]),mul(a[1],b[0])))
def dn(a):return (neg(a[0]),neg(a[1]))
zero=((0,),(0,));one=((1,),(0,));X=((0,1),(0,));prev=zero;P=one;dprev=zero;dP=zero;coef=pow(49,-1,p);c=(-2*pow(49*9,-1,p))%p
for j in range(41):
 h=(j+pow(2,-1,p))%p;diag=((0,),(c*h**3%p,));dd=((0,),(3*c*h*h%p,));b=((coef*j*j%p,),(0,));db=((2*coef*j%p,),(0,));factor=dp(X,dn(diag));bs=dm(b,b);bds=dm(((2,),(0,)),dm(b,db));new=dp(dm(factor,P),dn(dm(bs,prev)));newd=dp(dp(dm(factor,dP),dn(dm(dd,P))),dp(dn(dm(bs,dprev)),dn(dm(bds,prev))));prev,P=P,new;dprev,dP=dP,newd
assert dP==((0,),((-2)%p,));Fpoly=sp.Poly.from_list(list(reversed(P[0])),gens=x,modulus=41);factors=sp.factor_list(Fpoly)[1]
assert sorted((f.degree(),m) for f,m in factors)==sorted([(1,1)]*3+[(4,1)]*2+[(5,1)]*4+[(10,1)])
for f,m in factors:assert f.is_irreducible and m==1
print('PASS: independent literal Weyl carrier/order and deck orbit counts; Chebyshev and protected colors; exact tent integrals, 100 Laguerre triangular/Hardy identities; cubic trace sign; independent q-half dual-number continuant derivative -2η and irreducible degree multiset.')
