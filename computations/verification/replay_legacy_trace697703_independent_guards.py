if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
from itertools import product
# direct finite bare constant by weighted order shell, compare closed form S(u)
def w(t):return 16*max(F(0),1-4*abs(t-F(3,2)))**2
def S(u):return sum(w(F(3*s,u)) for s in range(u+1))
for u in range(1,500,2):
 M=(u+6)//12
 assert S(u)==32*(M-F(12*M*M,u)+F(12*M*(4*M*M-1),u*u))
print('canonical window odd shells 250')
def v7(n):
 r=0
 while n%7==0:n//=7;r+=1
 return r
for n in range(1,6):
 N=7**n
 v=sum(w(F(m,N))*F(7**(2*min(n,1+v7(m//3))),N*N) for m in range((5*N+3)//4,(7*N)//4+1) if m%3==0)
 assert v==S(7)+sum(F(1,7**(2*r))*(S(7**(r+1))-S(7**r)) for r in range(1,n))
 print('finite bare 7 clock',n,float(v))
# exact closed infinite periodic tail formula
C=F(48,49)*(F(56,9)/(1-F(1,7))-F(32,7)/(1-F(1,343))+(-440+F(280,7**4))/(441*(1-F(1,7**8))))
assert C==F(187432,114095)
print('limit',C)
# ordinary alias sign composition and midpoint pairing
N=0
for M in (3,5,7,9,11):
 def eps(v,a):return (-1)**(v[0]*a[1]+v[1]*a[0]+M*a[0]*a[1])
 def dot(x,y):return x[0]*y[0]+x[1]*y[1]
 def J(x):return (x[1],-x[0])
 for v in product(range(M),repeat=2):
  for a,b in product(product((0,1),repeat=2),repeat=2):
   assert eps(v,a)*eps(v,b)==eps(tuple(v[i]+M*a[i] for i in range(2)),tuple(b[i]-a[i] for i in range(2)))
   ell=tuple((a[i]+2*b[i]) for i in range(2))
   assert -dot(tuple(-x for x in J(ell)),J(v))==dot(ell,v)
   N+=1
print('alias and midpoint sign cases',N)
# support Möbius exact endpoint simple finite rational values
for a in range(51):
 q=F(a,50)
 p0=q;p1=1-q;p2=1-q;p12=q-1-1+q
 assert p0+p1+p2+p12==q
 assert p12==-2*(1-q)
print('Möbius endpoint cases 51')
