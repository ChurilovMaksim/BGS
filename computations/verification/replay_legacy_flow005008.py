#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import factorial
import sympy as s
def add(a,b):
 c=defaultdict(F,a)
 for w,v in b.items():c[w]+=v
 return {w:v for w,v in c.items() if v}
def scale(a,k):return {w:v*k for w,v in a.items() if v*k}
def mul(a,b):
 c=defaultdict(F)
 for w,v in a.items():
  for x,y in b.items():
   if len(w+x)<=4:c[w+x]+=v*y
 return {w:v for w,v in c.items() if v}
def exp(a):
 c={'':F(1)};p=c
 for k in range(1,5):
  p=mul(p,a);c=add(c,scale(p,F(1,factorial(k))))
 return c
W=mul(mul(exp({'A':-F(1)}),exp({'A':F(1),'D':-F(1)})),exp({'D':F(1)}))
P=add(W,{'':-F(1)})
L=add(P,scale(mul(P,P),-F(1,2)))
assert all(len(w)>=2 for w in L)
assert {w:v for w,v in L.items() if len(w)==2}=={'AD':F(1,2),'DA':-F(1,2)}
assert {w:v for w,v in L.items() if len(w)==3}=={w:F(v,6) for w,v in [('ADD',1),('AAD',-1),('DAD',-2),('ADA',2),('DAA',-1),('DDA',1)]}
listed={'ADDD':1,'AADD':-1,'DADD':-3,'AAAD':1,'ADAD':2,'DDAD':3,'AADA':-3,'ADAA':3,'DAAA':-1,'DADA':-2,'DDAA':1,'DDDA':-1}
assert {w:v for w,v in L.items() if len(w)==4}=={w:F(v,24) for w,v in listed.items()}
def cx(x):return s.expand_complex(x).expand()
def re(x):return s.re(cx(x))
def im(x):return s.im(cx(x))
def c(v):return s.conjugate(v)
def phase(a):return cx((1+s.I*s.Rational(a))/(1-s.I*s.Rational(a)))
cases=0; checks=0; wick=0
for N in range(2,7):
 for shift in (0,1):
  z=[phase(s.Rational(2*j+shift,3+j)) for j in range(N)]
  if len(set(z))!=N:continue
  def p(k):return cx(sum(x**k for x in z))
  ps={k:p(k) for k in range(-16,17)}
  def p(k):return ps[k]
  def m(k):return p(k)/N
  # Covariance exact radial divergence and score. cot(δ/2)=i(zj+zk)/(zj-zk).
  v=lambda j,k:(1-re(m(2)/(z[j]*z[k])))/N
  cov=lambda j,k:(v(j,j) if j==k else 0)-(1-re((z[j]/z[k])**2))/N**2
  score=[cx(sum(s.I*(z[j]+z[k])/(z[j]-z[k]) for k in range(N) if j!=k)) for j in range(N)]
  assert cx(sum(z[k]**2*score[k] for k in range(N))-s.I*((N-2)*p(2)+p(1)**2))==0;checks+=1
  # Derivative from each covariance matrix entry, retaining derivative m2.
  co=m(2)+m(1)**2/2;d=m(2)*m(-1)/2
  A=[]
  for j in range(N):
   div=-2*im(m(2)*z[j]**-2)/N+sum(2*im((z[j]/z[k])**2)/N**2 for k in range(N) if k!=j)
   div=cx(div)
   assert div==cx(-4*im(m(2)*z[j]**-2)/N)
   raw=cx(sum(v(j,k)*s.I*(z[j]+z[k])/(z[j]-z[k])/2 for k in range(N) if k!=j))
   a=-im(co*z[j]**-2+d*z[j]**-1);A.append(a)
   assert cx((div+sum(cov(j,k)*score[k] for k in range(N)))/2-raw-a)==0
   grad=4*im(p(2)*z[j]**-2)+2*im(p(1)**2*z[j]**-2+p(2)*p(-1)*z[j]**-1)/N
   assert cx(a+grad/(4*N))==0
   checks+=3
  assert sum(A)==0;checks+=1
  for k in range(1,7):
   # E Tr X U^l X U^(k-l) via direct covariance entries.
   drift=-s.Rational(k,2)*sum(sum((v(j,b)-(1-re((z[j]/z[b])**2))/N**2*int(j==b))*z[b]**ell*z[j]**(k-ell) for j,b in product(range(N),repeat=2)) for ell in range(k))
   pred=-s.Rational(k,2*N)*sum(p(ell)*p(k-ell) for ell in range(k))+s.Rational(k,4*N*N)*(p(2)*sum(p(ell-1)*p(k-ell-1) for ell in range(k))+p(-2)*sum(p(ell+1)*p(k-ell+1) for ell in range(k)))
   assert cx(drift-pred)==0
   field=cx(k*s.I*sum(a*x**k for a,x in zip(A,z)))
   assert cx(field+s.Rational(k,2)*(co*p(k-2)-c(co)*p(k+2)+d*p(k-1)-c(d)*p(k+1)))==0
   checks+=2
   for h in range(-6,7):
    Q=cx(sum(cov(j,b)*z[j]**k*z[b]**h for j,b in product(range(N),repeat=2)))
    pred=m(k+h)-(m(2)*m(k+h-2)+m(-2)*m(k+h+2))/2-m(k)*m(h)+(m(h+2)*m(k-2)+m(h-2)*m(k+2))/2
    assert Q==cx(pred);checks+=1
  # Wick fourth-degree word via diagonal powers and explicit all three pair partitions.
  for x in z:
   w4=0
   for w,k in listed.items():
    b=[int(ch=='D') for ch in w]; a1,a2,a3=[b[i+1]-b[i] for i in range(3)]
    w4+=s.Rational(k,24)*x**(b[0]-b[3])*(m(a1)*m(a3)*x**a2+x**(a1+a2+a3)/N**2+m(a2)*m(a1+a3))
   pred=s.Rational(3,8)*(m(1)/x-m(-1)*x)+s.Rational(1,12)*(m(1)**2/x**2+m(2)*m(-1)/x-m(-1)**2*x**2-m(-2)*m(1)*x)
   assert cx(w4-pred)==0;wick+=1
  cases+=1
print('PASS BCH through degree 4; rational phase cases',cases,'radial/trace/gradient checks',checks,'Wick fourth drift checks',wick)
