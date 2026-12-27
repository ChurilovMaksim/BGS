if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import factorial
from sympy import symbols, integrate
# 1131 count integer minorant and finite void floor
D=F(41,5); delta=F(717,20000); q=F(100,39)*delta
assert 1-(2+F(7,10))/D-q==F(61701,106600)
assert 1-(F(13,2)+F(7,10))/D-q==F(3201,106600)
for t in range(1,8):
 for x in range(50):assert x*(x-1)>=2*t*x-t*(t+1)*(x>0)
assert F(22,1000)**3==F('0.000010648')
# 1132 relative repeat denominator ratio
for lam in [5,17,41]:
 for m in range(1,8):
  u=F(1,lam**m)
  ratio=(1-u)**2/(1-u*u)
  assert ratio==(1-u)/(1+u) and abs(1-ratio)<=2*u
# repeat bases: 5^(-1/6)<sqrt(.6)
assert F(1,5)<F(3,5)**3
# 1134 exact partition Mobius sums on small all-orbit assignments.
def partitions(n):
 if n==0:yield []; return
 for p in partitions(n-1):
  yield p+[[n-1]]
  for j in range(len(p)):yield p[:j]+[p[j]+[n-1]]+p[j+1:]
nchecks=0
for n in range(1,7):
 ps=list(partitions(n))
 for a in product(range(3),repeat=n):
  coeff=0
  for p in ps:
   if all(len({a[i] for i in part})==1 for part in p):
    mu=1
    for part in p:mu*=(-1)**(len(part)-1)*factorial(len(part)-1)
    coeff+=mu
  assert coeff==int(len(set(a))==n)
  nchecks+=1
print('1134 exact labelled partition inversion',nchecks)
# 1134 Gaussian endpoint coefficient and Abel squared polynomial
r=symbols('r')
assert ((2*r-r*r)**2).expand()==4*r**2-4*r**3+r**4
# 1136 Hölder exponent ledger
assert F(7,5)*F(9,10)>1
assert F(7,5)*F(19,10)-1>1
assert F(7,5)-F(1,2)<1
# 1135 contour arithmetic upper and normalized scalar damping
assert F(425,100)*(2*10**15)**2*10**45*20==34*10**76
assert F(1,20)*4<F(1,2) # weaker than log(lambda)>1
# 1137 odd canonical s² integral
s=symbols('s')
wleft=16*(1-4*(F(3,2)-s))**2
wright=16*(1-4*(s-F(3,2)))**2
I=integrate(s*s*wleft,(s,F(5,4),F(3,2)))+integrate(s*s*wright,(s,F(3,2),F(7,4)))
assert I==F(361,60)
print('1131/32 finite guards; 1135 contour, 1136 powers, 1137 weighted integral',I)
