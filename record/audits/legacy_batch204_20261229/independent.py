"""Finite exact controls for reference-calibration constants and Clark prefix."""
from fractions import Fraction as F
from itertools import product
from math import comb
from collections import Counter
import random
def need(x):
 if not x:raise ValueError('finite identity failed')
count=Counter();rng=random.Random(20932094)
# Boolean intersections recover exact joint bit distribution, including complement.
for q in range(1,8):
 words=list(product((0,1),repeat=q))
 for _ in range(40):
  mass=[rng.randrange(1,50) for x in words];Z=sum(mass)
  p={w:F(m,Z) for w,m in zip(words,mass)}
  moments={mask:sum(v for w,v in p.items() if all(w[j] for j in range(q) if mask>>j&1)) for mask in range(2**q)}
  for w,v in p.items():
   yes=sum((1<<j)*w[j] for j in range(q));zero=((1<<q)-1)^yes
   sub=zero;got=F(0)
   while True:
    got+=(-1)**sub.bit_count()*moments[yes|sub]
    if sub==0:break
    sub=(sub-1)&zero
   need(got==v);count['boolean']+=1
# Prefix rational series transformation g_alpha-1=alpha h/(1+(1-alpha)h).
for L in range(2,14):
 for _ in range(60):
  delta=F(1,100)
  h=[F(0)]+[F(rng.randrange(-10,11),1000) for j in range(L)]
  alpha=F(-1);v=[F(0)]*(L+1)
  for j in range(1,L+1):v[j]=alpha*h[j]-(1-alpha)*sum(h[k]*v[j-k] for k in range(1,j+1))
  for j in range(1,L+1):
   need(abs(v[j]-alpha*h[j])<=delta*((1+2*delta)**(j-1)-1))
   count['prefix']+=1
# Clock circulant eigenvalue and inverse differential squared identities
# using alpha=-1 and alpha=i in complex rational coordinates.
for n in range(2,151):
 for d in range(1,n):
  for c in (-1,0):
   # cos(phi)=c; s²=(1-c)/2
   lam2=F((n-d)**2+d*d+2*c*d*(n-d),n*n)
   sin2=F(1-c,2)
   need(1-lam2==4*sin2*d*(n-d)/n**2)
   deriv2=F(n*n,1)/(4*sin2*d*d*(n-d)**2)
   need(deriv2*(1-lam2)**2==4*sin2/n**2)
   count['clock']+=1
# Fredholm absolute tail majorant: factorial ratio geometric bound exact.
for R in range(2,12):
 A=8*R
 for K in range(A,A+20):
  v=F(A**(K+1),__import__('math').factorial(K+1))
  ratio=F(A,K+2)
  tail=sum(F(A**j,__import__('math').factorial(j)) for j in range(K+1,K+21))
  need(tail<=v/(1-ratio));count['tail']+=1
print('PASS independent finite identities',dict(count),'total',sum(count.values()))
