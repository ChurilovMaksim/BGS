if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import comb,factorial
from itertools import product
n=0
def ck(v):
 global n
 assert v
 n+=1
# Rooted two-source schedule count.
for m in range(3,30):
 for k in range(2,2*m-1):
  count=sum(comb(m-1,k1)*comb(m-1,k-k1)*factorial(k)
        for k1 in range(k+1) if k1<=m-1 and k-k1<=m-1)
  ck(count<=(2*m)**k)
# Exact sign-cone factorization in exponents.
sgn=lambda x:1 if x>=0 else -1
for u,s,u1,s1 in product(range(-4,5),repeat=4):
 a=sgn(u); b=sgn(s1)
 ck(abs(s1)-abs(u1)-abs(s)+abs(u)==b*(s1-s)-a*(u1-u)+(b*s-abs(s))+(a*u1-abs(u1)))
 ck(b*s-abs(s)<=0 and a*u1-abs(u1)<=0)
# Triangle magnetic phase (angle in pi N units).
def sig(x,y):return x[0]*y[1]-x[1]*y[0]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
for x,w,v in product(list(product(range(-2,3),repeat=2)),repeat=3):
 y=add(x,w); z=add(y,v)
 ck(sig(y,z)+sig(z,x)-sig(y,x)==sig(w,v))
# e^1.2 / lambda and graph weighted contraction: rational upper.
t=F(6,5); E=sum(t**i/factorial(i) for i in range(15))+t**15/factorial(15)/(1-t/16)
ck(E<F(33,10)+F(1,20))
ck(F(1,5)*E<1)
ck(E<F(58,10))
print('exact guards:',n)
