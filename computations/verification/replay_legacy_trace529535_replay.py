if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from math import comb,gcd,factorial
import random
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
# Constants in degree-uniform alignment, square-score and forced resolvent
for s in range(1,101):
 G=8*s; b=Q(1,10**12*s); eta=Q(1,10**8)
 assert 30000*eta+2*10**5*G*b+10**6*G**2*b*b<Q(1,10)
 assert 30000*eta+2*10**5*G*b+Q(2,1000)+1001**2*G**2*b*b<Q(1,10)
 assert 20*(81*s*s*b*b)**2<=Q(1,5)
 assert 8000*s*(s+1)**(2*s)<=10**4*(s+1)**(2*s+1)
# direct partition inclusion-exclusion using finite cyclic label exponents/roots of unity as group ring
from collections import Counter
def partitions(seq):
 if not seq:yield ();return
 a,*tail=seq
 for p in partitions(tail):
  yield ((a,),)+p
  for i,b in enumerate(p):yield p[:i]+((a,)+b,)+p[i+1:]
r=random.Random(529535); rows=0
for k in range(1,6):
 for N in range(k,8):
  for trial in range(20):
   m=13; a=[r.randrange(m) for _ in range(N)]; h=[r.randrange(-5,6) for _ in range(k-1)];h.append(-sum(h)); direct=Counter(); resto=Counter()
   for I in product(range(N),repeat=k):
    if len(set(I))==k:direct[sum(h[i]*a[I[i]] for i in range(k))%m]+=1
   for p in partitions(list(range(k))):
    coeff=1
    for b in p:coeff*=(-1)**(len(b)-1)*factorial(len(b)-1)
    for J in product(range(N),repeat=len(p)):
     resto[sum(sum(h[i] for i in b)*a[j] for b,j in zip(p,J))%m]+=coeff
   assert all(direct[i]==resto[i] for i in range(m)); rows+=1
# two-source lattice lift, exact Binet-independent recurrence
U=[0,1]
for i in range(2,21):U.append(6*U[-1]-U[-2])
ct=0
for l in range(2,18):
 u=U[l];v=U[l-1]
 assert gcd(u,v)==1
 for a,b in product(range(-5,6),repeat=2):
  t=[0]+[Q(a*U[l-j]+b*U[j],u) for j in range(1,l)]+[0]
  assert all(6*t[j]-t[j-1]-t[j+1]==a*(j==1)+b*(j==l-1) for j in range(1,l))
  assert (a+b*v)%u==((a*U[1]+b*U[l-1])%u)
  ct+=1
# generalized cat selection, higher bare clocks no integer on given displacement
# enumerate small matrices SL2(Z), positive trace, nonzero c
mc=0
for a,b,c,d in product(range(-5,6),repeat=4):
 if a*d-b*c!=1 or a+d<=2 or not c:continue
 k1=1-d;k2=a-1;L=a+d
 assert (a*k1+b*c,c*k1+d*c)==(k2,c)
 u,v=1,0
 for h in range(1,9):
  if h>1:assert 0<v+1<u and (v+1)%u!=0
  u,v=L*u-v,u
 for N in range(3,20,2):
  if gcd(N,c)==1:assert [k for k in range(N) if (c*k+d*c-c)%N==0]==[k1%N]
 mc+=1
# Bare Pell mark lag divisibility and first surviving harmonics
D=[1,3]
for j in range(2,21):D.append(6*D[-1]-D[-2])
assert all(D[j]**2-8*U[j]**2==1 for j in range(21))
assert [j for j in range(1,21) if (D[j]-1)%U[j]==0]==[1]
# Dirichlet simultaneous recurrence direct rational boxes and original spacing exclusion
rr=0
for N in range(2,6):
 K=5
 for trial in range(30):
  vv=[Q(r.randrange(97),97) for i in range(N)]; seen={}
  for q in range(K**N+1):
   key=tuple(int((q*v%1)*K) for v in vv)
   if key in seen:
    d=q-seen[key]; assert 1<=d<=K**N; assert all(min(d*v%1,(-d*v)%1)<Q(1,K) for v in vv);break
   seen[key]=q
  else:assert False
  rr+=1
for p in range(5,1000,2):
 assert Q(117,200*p)<Q(2,5) and Q(p,p+1)-Q(117,200*p)>Q(3,5)
print('PASS partition-ring rows',rows,'two-end rational Dirichlet systems',ct,'general cats',mc,'simultaneous rational recurrences',rr,'plus FGR margins and Pell-mark guards')
