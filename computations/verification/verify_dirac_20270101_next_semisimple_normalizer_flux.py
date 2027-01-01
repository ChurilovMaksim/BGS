#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations
from math import gcd,lcm,prod,pi,ceil
from fractions import Fraction as F
import random,json,numpy as np
rng=random.Random(741);ng=np.random.default_rng(413)
def cycles(p):
 seen=set();cc=[]
 for i in range(len(p)):
  if i in seen:continue
  q=[];j=i
  while j not in seen:seen.add(j);q.append(j);j=p[j]
  cc.append(q)
 return cc

def kron_all(xs):
 z=np.array([[1+0j]])
 for a in xs:z=np.kron(z,a)
 return z

def perm_gate(p,d):
 n=d**len(p);P=np.zeros((n,n));
 for tup in product(range(d),repeat=len(p)):
  # action moves tensor factors by p
  out=[0]*len(p)
  for i,j in enumerate(p):out[j]=tup[i]
  I=np.ravel_multi_index(tup,(d,)*len(p));J=np.ravel_multi_index(out,(d,)*len(p));P[J,I]=1
 return P

def unitary(n):
 z=ng.normal(size=(n,n))+1j*ng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))

c_trace=0;c_order=0;c_split=0;c_count=0;c_wrap=0;adverse=0
for d in (2,3,4):
 for r in range(2,5):
  if d**r>256:continue
  for _ in range(10):
   p=list(range(r));rng.shuffle(p);cc=cycles(p);xs=[unitary(d) for _ in range(r)];P=perm_gate(p,d);G=kron_all(xs)@P
   target=1+0j
   for c in cc:
    a=np.eye(d,dtype=complex)
    for i in c[::-1]:a=a@xs[i]
    target*=np.trace(a)
   assert abs(np.trace(G)-target)<1e-10
   moved=prod(d**len(c) for c in cc if len(c)>1)
   normtr=abs(np.trace(G))/(d**r)
   assert normtr<=1/(moved**.5)+1e-10
   c_trace+=1
for r in range(2,13):
 for _ in range(70):
  p=list(range(r));rng.shuffle(p);cc=cycles(p);L=lcm(*(len(c) for c in cc))
  small=int(r**.5);bound=prod(range(1,small+1))*r**ceil(r/(small+1));assert L<=bound
  # exact order verifies the same power on every orbit
  assert all(L%len(c)==0 for c in cc); c_order+=1
# Product-dimension split and spectator Lie dimension bound in finite integer scale.
for _ in range(850):
 ds=[rng.randint(2,24) for _ in range(rng.randint(2,9))];D=prod(ds);M=2+rng.randrange(3)
 if D<M**3:continue
 if max(ds)>D/M:
  big=max(ds);small=ds.copy();small.remove(big);assert prod(small)<M
  assert sum(d*d for d in small)<=prod(small)**2
 else:
  mid=[u for u in ds if M<=u<=D/M]
  if mid:u=mid[0]
  else:
   assert all(x<M for x in ds);u=1
   for d in ds:
    u*=d
    if u>=M:break
  assert D%u==0 and u>=M and D//u>=M
 c_split+=1
# exact counting of near-flux candidates with both nonzero local indices,
# including arbitrary gcd and each varying permutation exponent L.
for _ in range(420):
 u=rng.randrange(50,150);v=rng.randrange(50,150);max1=rng.randrange(1,5);max2=rng.randrange(1,5);Lmax=rng.randrange(1,8);e=rng.randrange(0,4)
 # each (k1,k2,L) determines an interval of at most 2e+1 integer m
 candidates=set()
 for k1 in range(-max1,max1+1):
  for k2 in range(-max2,max2+1):
   if not k1 or not k2:continue
   s=v*k1+u*k2
   for L in range(1,Lmax+1):
    mset={m for m in range(1,35) if abs(m*L-s)<=e};assert len(mset)<=2*e+1;candidates.update(mset)
 assert len(candidates)<=4*max1*max2*Lmax*(2*e+1);c_count+=1
# Exact rational angle sum and wrap bound (turns), with paired large angles
# and arbitrary product dimensions; bad crossing requires one large factor.
for _ in range(600):
 u=rng.randint(3,14);v=rng.randint(3,14);M=60
 a=[F(rng.randint(-30,30),M) for _ in range(u)];b=[F(rng.randint(-30,30),M) for _ in range(v)]
 raw=sum(a)*v+sum(b)*u
 vals=[];cross=0
 for x,y in product(a,b):
  z=x+y;w=z-(z+F(1,2)).__floor__();vals.append(w)
  if w!=z:
   cross+=1;assert abs(x)>F(1,6) or abs(y)>F(1,6)
 assert abs(sum(vals)-raw)<=cross
 assert cross<=v*sum(abs(x)>F(1,6) for x in a)+u*sum(abs(y)>F(1,6) for y in b)
 c_wrap+=1
# A big swap defeats the moved-dimension claim if no fixed nonzero trace anchor.
for d in (2,3,4,8,16):
 assert abs(np.trace(perm_gate([1,0],d))/(d*d)-1/d)<1e-13;adverse+=1
print(json.dumps(dict(tensor_permutation_trace=c_trace,cycle_orders=c_order,balanced_splits=c_split,flux_integer_controls=c_count,principal_wrap_controls=c_wrap,missing_anchor_adverse=adverse,scope='finite only; compact classification and actual native asymptotic proof not formalized'),sort_keys=True))
