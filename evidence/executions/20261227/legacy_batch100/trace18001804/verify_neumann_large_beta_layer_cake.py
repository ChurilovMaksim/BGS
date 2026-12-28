"""Exact geometric guard for adaptive flattened Fourier weight.
Numerical operator check only supplements exact layer-cake proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import math
import numpy as np
from random import Random
# Coordinate pair a+b sqrt(2), exact comparison.
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def plus(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[0],-x[1]
def sign(x):
 a,b=x
 if a==0:return (b>0)-(b<0)
 if b==0:return (a>0)-(a<0)
 if a*b>0:return (a>0)-(a<0)
 return ((a*a>2*b*b)-(a*a<2*b*b))*((a>0)-(a<0))
def ab(x):return x if sign(x)>=0 else neg(x)
def ge(x,y):return sign(sub(x,y))>=0
def gt(x,y):return sign(sub(x,y))>0
def uv(k):a,b=k;return ((a,Q(b,2)),(a,Q(-b,2)))
def T(k):a,b=k;return 3*a+2*b,4*a+3*b
def pos(x):return x if sign(x)>0 else (0,0)
def chi(x,a):return pos(sub(x,a))
R=(Q(8),0);a=(Q(6),0);b=(Q(102,25),0)
vs=[]
for i in range(-5,6):
 for j in range(-6,7):
  if all(ge(b,ab(c)) for c in uv((i,j))):vs.append((i,j))
def cls(u,s):
 if gt(u,R):return 2
 if gt(s,R):return 0
 return 1
tot=0;ext=0
for i in range(-14,15):
 for j in range(-20,21):
  k=(i,j);u,s=map(ab,uv(k));cl=cls(u,s)
  for v in vs:
   K=plus(T(k),v);U,S=map(ab,uv(K));cl2=cls(U,S)
   su=sub(chi(s,a),chi(S,a));uu=sub(chi(U,a),chi(u,a));drop=plus(su,uu)
   assert sign(su)>=0 and sign(uu)>=0
   assert cl2>=cl
   if cl!=1:
    assert ge(drop,(Q(2),0));ext+=1
   tot+=1
# Exact scalar margins using lambda^-1<43/250=.172, lambda>29/5=5.8.
assert Q(51,100) < (1-Q(43,250))*Q(3,4)
assert 1-Q(43,250)-Q(51,100)>Q(1,4)
assert (Q(29,5)-1)-Q(51,100)>Q(1,4)
assert Q(5*272,100*32)<Q(1,2) # e<2.72.
# Arbitrary coherent signed amplitudes under order-supported layer cake.
rng=np.random.default_rng(42)
for n in (3,7,15,32):
 for _ in range(20):
  wi=np.exp(rng.uniform(-2,2,n));wo=np.exp(rng.uniform(-2,2,n))
  q=.7
  mask=rng.random(n)<.5
  c=wi*np.where(mask,1,q)
  A=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))*(wo[:,None]<=c[None,:])
  no=np.linalg.norm(A,2)
  if no:
   B=wo[:,None]*A/c[None,:]
   assert np.linalg.norm(B,2)<=no+1e-10
print('PASS exact signed-edge plateaus:',tot,'exterior:',ext,'plus 80 coherent ordinary support checks')
