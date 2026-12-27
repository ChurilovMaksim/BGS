if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
n=0
def ck(x):
 global n
 assert x;n+=1
# Equal-length exchange is a bijection and local relaying consumes all dates once.
for M in range(1,10):
 S=40*M; L=4*S; A=S//2;B=A+S;C=A+2*S;D=A+3*S
 pi=lambda t:t+2*S if A<=t<B else t-2*S if C<=t<D else t
 ck(sorted(map(pi,range(L)))==list(range(L)))
 ck(all(pi(pi(t))==t for t in range(L)))
 ck(min(A,L-D)>=10*M and min(B-A,C-B,D-C)>=20*M)
 for flags in product(range(4),repeat=4):
  # sample four distinct endpoint dates; one tagged chain per one integer length
  ts=[A,B,C,D]
  nodes=[(i,j) for i,Lt in enumerate(flags) for j in range(max(0,Lt-1))]
  # make disjoint tagged endpoint/date sets
  left=set(range(L))|set(nodes); right=set(range(L))|set(nodes)
  mapping={t:pi(t) for t in range(L) if t not in ts}
  for i,t in enumerate(ts):
   chain=[t]+[(i,j) for j in range(max(0,flags[i]-1))]+[pi(t)]
   for x,y in zip(chain,chain[1:]):mapping[x]=y
  ck(set(mapping)==left and set(mapping.values())==right and len(mapping)==len(set(mapping.values())))
# IVT endpoint leading magnitude with rho >= .5 and square 4x4.
ck(F(1,2)*4*4==8)
# fixed exponent budgets, actual logarithmic constants used by J.
ck(F(12,100)+F(25,100)*F(1609,1000)>F(501,1000)) # ln5 >1.609
ck(F(33,100)*F(1609,1000)>F(501,1000))
ck(F(499,1000)-F(25,100)*F(1764,1000)>F(57,1000)) # ln5.829 <1.764
ck(F(501,1000)-F(1,2)<F(1,100))
print('exact guards:',n)
