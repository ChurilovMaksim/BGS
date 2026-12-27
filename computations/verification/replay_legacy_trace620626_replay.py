if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from math import comb
from collections import Counter

# Conservative reserve capacities: enumerate all feasible residual counts, reserves
# and discrepancy, including inconsistent values excluded from the actual certificate.
checks=0
for xp,yp,a,b in product(range(9),repeat=4):
 if a>xp or b>yp:continue
 d=xp-yp;u=max(a,b+d);v=max(b,a-d)
 assert 0<=u<=xp and 0<=v<=yp and u-v==d
 assert xp-u==yp-v
 checks+=1

# Exact Jackson kernel cosine moment: coefficient convolution by shifted triangular sequences.
for d in range(1,501):
 a={j:d-abs(j) for j in range(1-d,d)}
 den=sum(x*x for x in a.values())
 num=sum(a.get(j,0)*a.get(j+1,0) for j in range(-d,d+1))
 assert Q(num,den)==1-Q(3,2*d*d+1)
# Fixed-order inclusion-exclusion remainder, including r=0 and exact full sets.
bonf=0
for n in range(27):
 for r in range(n+1):
  for j in range(1,31):
   # exact B subset of occupied A, hence exact-full indicator iff n=r
   approx=sum((-1)**k*comb(n-r,k) for k in range(min(j,n-r+1)))
   assert abs(approx-int(n==r))<=comb(n-r,j)
   bonf+=1
# Signed angular action cocycle and invariance mod one under fixed L.
def a(z,v):return -(z[0]*v[1]-z[1]*v[0])/2+Q(v[0]*v[1],2)
def mat(z):return (3*z[0]-4*z[1],-2*z[0]+3*z[1])
def add(x,y):return(tuple(i+j for i,j in zip(x,y)))
nphase=0
for i,j in product(range(5),repeat=2):
 z=(Q(i,5),Q(j,5))
 for v,w in product(list(product(range(-2,3),repeat=2)),repeat=2):
  assert (a(z,v)+a(add(z,v),w)-a(z,add(v,w))).denominator==1
  assert (a(mat(z),mat(v))-a(z,v)).denominator==1
  nphase+=1
# Exact scope negative control: cancellation of a soft constant bin says nothing about hard subsets.
w=(1,-1);p=(Q(1,2),Q(1,2))
for t in range(1,20):
 assert all(sum(w[i]*comb(t,r)*p[i]**r*(1-p[i])**(t-r) for i in range(2))==0 for r in range(t+1))
assert sum(w[i] for i in (0,))==1
print('reserve capacity cases',checks,'Jackson identities 500','Bonferroni bounds',bonf,'action parity cocycles',nphase,'soft-vs-hard falsifier PASS')
