if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import sympy as s
from collections import Counter
from math import factorial
from fractions import Fraction as F
from itertools import product, permutations
checks=0
# cubic Laurent polynomial exact coefficients
r={0:s.Integer(1)}
for k,v in [(1,s.Rational(1,2)),(6,-s.Rational(1,4)),(7,-s.Rational(1,2)),(8,-s.Rational(1,4))]:r[k]=r[-k]=v
rr=lambda b:r.get(b,0)
c={}
for b in range(-9,10):
 c[0,b]=s.Rational(1,2)*(abs(b)==7)+rr(b)/10 if False else s.Rational(1,2)*int(abs(b)==7)+s.sympify(rr(b))/10
 c[0,b]+= (rr(b-1)-rr(b+1))/(200*s.I) -s.Rational(1,10)*int(b==0)
 for a in [-1,1]: c[a,b]=rr(b)*(-3-a*4*s.I)/1000
c={k:s.expand(v) for k,v in c.items() if v!=0}
assert len(c)==32, len(c)
p={}
for (a,b),v in c.items():
 for (d,e),w in c.items():
  h=a*e-b*d
  z=c.get((-a-d,-b-e),0)
  p[h]=p.get(h,0)+v*w*z
p={k:s.simplify(v) for k,v in p.items() if s.simplify(v)!=0}
want={0:-s.Rational(273,20000)}
for k,val in [(1,9),(6,3),(7,-81),(8,3)]:want[k]=want[-k]=s.Rational(val,800000)
assert p==want,(p,want);checks+=len(c)**2
# modular residue polynomial filtration explicitly on monomials
mod=41
half=pow(2,-1,mod)
x=s.symbols('x')
for k in range(41):
 poly=s.Poly(36*x**(k+2)+23*(x+half)**2*(x+1)**k+23*(x-half)**2*(x-1)**k,x,modulus=mod)
 assert poly.degree()<=k
 assert int(poly.coeff_monomial(x**k))%mod==(16+23*(k+half)**2)%mod
 checks+=2
mult=Counter((16+23*(k+half)**2)%mod for k in range(41));assert len(mult)==21 and max(mult.values())==2;checks+=2
assert (-sum(factorial(20)//(factorial(j)**2*factorial(20-2*j))*36**(20-2*j)*37**j for j in range(11)))%41==40;checks+=1
# determinant Smith base, exact canonical four clock contribution
S=s.Matrix([[3,4],[2,3]])
assert S**5-s.eye(2)==41*s.Matrix([[82,116],[58,82]])
assert [int((S**j-s.eye(2)).det()) for j in range(1,5)]==[-4,-32,-196,-1152]
assert sum(16*(1-4*abs(F(5*k,41)-F(3,2)))**2 for k in range(11,15))==F(35648,1681)
checks+=6
# first-order detector isolation, exact finite guard until growth monotone
A=s.Matrix([[3,-2],[-4,3]]);v=s.Matrix([-1,-2])
for m in range(1,18):
 for j in range(m):
  l=A**(-j)*v-A**(m-j)*v
  if m>=2: assert abs(l[0])>9 or abs(l[1])>1
  else: assert l==s.Matrix([-2,0])
  checks+=1
# inverse coefficient/casimir lower bound for balanced highest weights
for N in range(2,9):
 for k in range(1,5):
  lam=[k]+[0]*(N-2)+[-k]
  C=sum(x*x for x in lam)+sum(lam[i]-lam[j] for i in range(N) for j in range(i+1,N))
  assert C>=2*N;checks+=1
# both clock intersections generate even sublattices
B=s.Matrix([[3,2],[4,3]])
assert ((B-s.eye(2))/2).det()==-1
assert s.Matrix([7,0])-3*B*s.Matrix([0,1])+9*s.Matrix([0,1])==s.Matrix([1,0]);checks+=2
print('exact rational, finite-field and integer checks:',checks)
print('Laurent coefficients:',p)
print('mod41 residue multiplicity histogram:',Counter(mult.values()))
