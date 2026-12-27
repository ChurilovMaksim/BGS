if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import comb
from collections import defaultdict
p=41
def w(t): return 16*max(0,1-4*abs(t-F(3,2)))**2
for n in range(1,4):
    N=p**n
    assert sum(w(F(m,N)) for m in range(N,2*N))/N == F(8,3)-F(32,3*N*N)+F(8,N**3)
print('canonical Riemann means',3)
assert sum(w(F(5*j,41)) for j in range(11,15)) == F(35648,1681)
assert w(F(3,2)+F(5,82))==F(15376,1681)
print('revival weights',5)
count=0
for n,m in product(range(1,7),repeat=2):
 if n>=m:continue
 for a,b,z,t in product([2,9,53,82],[2,9,53,54],[-3,0,5],[-3,0,5]):
    assert z+F(a,40*p**(n-1))!=t+F(b,40*p**(m-1))
    count+=1
print('distinct rational conductors',count)
count=0
for K in range(1,13):
 for prob in map(lambda a:F(a,10),range(11)):
    bins=[F(0)]*3
    for k in range(K+1):
       j=min(2,3*k//K)
       bins[j]+=comb(K,k)*prob**k*(1-prob)**(K-k)
    assert sum(bins)==1 and min(bins)>=0
    count+=1
print('coarse bin partitions',count)
# Free reduced words, transform Nielsen basis s=lb.
def red(w):
 out=[]
 for x in w:
    if out and out[-1]==-x:out.pop()
    else:out.append(x)
 return tuple(out)
def inv(w):return tuple(-x for x in w[::-1])
def nl(w):
 o=[]
 for x in w:o.extend({1:(1,-2),-1:(2,-1),2:(2,),-2:(-2,)}[x])
 return red(o)
ws=set(nl(w) for l in range(1,5) for w in product([1,2,-1,-2],repeat=l) if red(w)==w)
bank=[w for w in ws if abs(w[0])==2]
count=0
for u,v in product(bank,repeat=2):
 for j in [-2,-1,1,2]:
    s=(1 if j>0 else -1,)*abs(j)
    assert red(s+v+inv(s))!=u
    count+=1
print('anchored Nielsen noncollision',count)
# Geometry: all odd supported m and allowed d for modest sizes.
count=0
for m in range(51,181,2):
 for d in range((7*m+19)//20,2*m//5+1):
    r=m-2*d
    assert r%2 and F(m,5)<=r<=F(3*m,10)<d and d-F(m,3)>=F(m,60)
    for dp in range((7*m+19)//20,2*m//5+1):
       if dp==d:continue
       assert dp%d and (dp-m)%d
       assert r<min(dp,m-dp)
       count+=1
print('macroscopic cross-duration checks',count)
