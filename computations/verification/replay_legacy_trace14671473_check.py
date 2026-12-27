if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
import sympy as s
from itertools import product
from math import comb
n=0
def ck(b):
 global n
 assert b
 n+=1
# Pell anisotropic escape and witness inverse-orbits
lam=3+2*s.sqrt(2)
ck((1-1/lam)*s.sqrt(2)>1)
L=s.Matrix([[3,-4],[-2,3]]); invt=L.T.inv()
for j in [(1,0),(0,1),(1,1)]:
 v=s.Matrix(j)
 for i in range(1,25):
  v=invt*v;ck(v[1]>=3)
for (a,b) in product(range(-20,21),repeat=2):
 if (a,b)==(0,0):continue
 ck(abs(2*a*a-b*b)>=1)
# Coarse numeric margins, exact rational constants
ck(F(5,1000)/7208-F(10**6,10**80)>F(6,10**7))
ck(F(6,10**7)>8*F(1,10**10))
ck(F(10**16,10**80)*10**30<F(1,2*10**10))
ck(F(6,10**20)*2<F(2,10**19))
# adaptive exponents arithmetic (independent samples of admissible parameters)
for beta in [F(1,20),F(1,4),F(49,100)]:
 for A in range(3,25):
  ck(1-A<=-beta*A)
# exact recurrence threshold expansion: indicator n>=h represented via subsets.
for m in range(1,15):
 for h in range(1,m+1):
  for count in range(m+1):
   total=sum((-1)**(j-h)*comb(j-1,h-1)*comb(count,j) for j in range(h,count+1))
   ck(total==int(count>=h))
# Growth factors stage inequalities
for s0 in range(1,51):
 j=s0+2
 lowshift=F(1)-F(1,4*s0)
 highshift=F(1)-F(1,8*s0)
 ck(1-j+s0*lowshift==F(-5,4))
 ck(2-j+s0*highshift==F(-1,8))
# Hodge + approximate cylinder pointwise exact algebra on polynomial H.
x,y=s.symbols('x y');H=x**2+x*y+2*y**2
Hxx=s.diff(H,x,2);Hxy=s.diff(H,x,y);Hyy=s.diff(H,y,2);D=s.Matrix([[Hxx,Hxy],[Hxy,Hyy]]).det(); slope=-Hxy/Hxx; S=s.symbols('S')
ck(s.Matrix([[Hxx,Hxy],[Hxy,Hyy]])*s.Matrix([S,1])==s.Matrix([Hxx*(S-slope),s.expand(Hxy*(S-slope)+D/Hxx)]))
print('exact guards:',n)
