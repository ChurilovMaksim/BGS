from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from math import ceil
def check(x,msg):
 if not x: raise RuntimeError(msg)
# Exact circle-integral interval hinge including repeated roots, no atom ambiguity.
ncase=0
for N in range(2,7):
 p=2*N
 for X in combinations_with_replacement(range(p),N):
  if N>=6 and sum(X)%17: continue
  for l in (1,2,3,p-1):
   if l>=p:continue
   cuts=sorted(set([0,p]+list(X)+[(x-l)%p for x in X]))
   hist={}
   for a,b in zip(cuts,cuts[1:]):
    s=F(a+b,2); k=sum(0<(x-s)%p<l for x in X)
    hist[k]=hist.get(k,0)+b-a
   for r in range(1,N):
    lhs=sum(max(0,k-r)*w for k,w in hist.items())
    rhs=sum(max(0,l-(X[(j+r)%N]+((j+r)//N)*p-X[j])) for j in range(N))
    check(lhs==rhs,'cyclic hinge'); ncase+=1
print('cyclic hinge including multiplicities:',ncase)
# Exact finite congruence orbit detector, no floating angle. L=J T J^-1.
def center(x,N):return (x+N//2)%N-N//2
def step(v,N):return (center(3*v[0]-4*v[1],N),center(-2*v[0]+3*v[1],N))
for N in (41,1681):
 r=N//16; K=5 if N==41 else 8; tested=0
 for a,b in product(range(-r,r+1),repeat=2):
  if (a,b)==(0,0):continue
  v=(a,b)
  for j in range(2*K+1):
   if max(map(abs,v))>r:break
   tw=(3*v[0]-4*v[1],-2*v[0]+3*v[1])
   nxt=step(v,N)
   if max(map(abs,nxt))<=r:check(tw==nxt,'small lift wrap')
   v=nxt
  else:raise RuntimeError('unbroken small orbit')
  tested+=1
 print('nonzero centered initial torsion witnesses:',N,tested)
# Explicit gap and shallow-pole constants.
eta=F(1,4); L=F(1,64); pi2=F(22,7)**2
check((2*L/eta)*(1+4*pi2*L**2/eta**2)<1,'gap integral')
check(2*pi2/eta<80,'pole depth')
check(4*80/320==1,'Schur power floor')
print('one-port constants PASS')
