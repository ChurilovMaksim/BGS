if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from math import sqrt,exp,log,ceil
import json,random
rng=random.Random(501507)
lam=3+2*sqrt(2); L=1+sqrt(2)
assert 1-1.6/log(lam)>.09
assert .8+72*sqrt(2)/100-22*.09<-.15
assert 1.6-.75*log(10)<-.12
assert 1.6-2<-.39
assert (8-1/7)*2*sqrt(2)>22 and Q(1,7)*Q(4,5)>Q(1,10)
# exact shooting register relation via arbitrary modular inverse not needed.
regs=0
for a,b,c,d in [(3,2,4,3),(2,1,1,1),(1,1,2,3),(3,1,2,1),(4,3,1,1),(3,-2,-4,3),(5,2,2,1)]:
 if a*d-b*c!=1:continue
 for den in range(abs(c)):
  for _ in range(100):
   K=Q(rng.randrange(-30,31)*abs(c)+den,abs(c)); C=rng.randrange(-10,11)
   path=[(K,C)];h=[]
   ell=5
   for i in range(ell):
    p,z=rng.randrange(-5,6),rng.randrange(-5,6);h.append((p,z))
    K,C=a*K+b*C+p,c*K+d*C+z;assert C.denominator==1; path.append((K,C))
   A=-path[0][1];B=-path[-1][1]
   u=[0,1]
   for j in range(ell-1):u.append((a+d)*u[-1]-u[-2])
   beta=[Q(0)]+[Q(u[ell-i],u[ell]) for i in range(1,ell)]+[Q(0)]
   H=[c*h[i-1][0]-a*h[i-1][1]+h[i][1] for i in range(1,ell)]
   D1=beta[1]*A+Q(B,u[ell])+sum(beta[i]*H[i-1] for i in range(1,ell))
   assert D1==-path[1][1]
   assert d*A-D1-h[0][1]==c*path[0][0]
   for i in range(ell):assert (c*path[i+1][0]-a*c*path[i][0])%abs(c)==0
   regs+=1
# Independently compute rational ranks from the exact jet table.
from pathlib import Path
p=Path(__file__).resolve().parents[2]/'evidence/executions/20261211/native-low-clock-filtration/native_two_clock_exact_action_filtration.json'
table=json.load(open(p))['exact_action_derivative_jets']
def rank(A):
 A=[r[:] for r in A];k=0
 for j in range(9):
  ii=next((i for i in range(k,len(A)) if A[i][j]),None)
  if ii is None:continue
  A[k],A[ii]=A[ii],A[k];v=A[k][j];A[k]=[x/v for x in A[k]]
  for i in range(k+1,len(A)):
   v=A[i][j]
   A[i]=[a-v*b for a,b in zip(A[i],A[k])]
  k+=1
 return k
rows=[];ranks=[]
for row in table:
 rows+=[[Q(t[0],t[2]) for t in row],[Q(t[1],t[2]) for t in row]]
 ranks.append(rank(rows))
assert ranks==[2,4,5,6,7,8,9]
# Moments terminal radial law by elementary weighted pair count.
weights=[Q(1)]*8+[Q(2)]*2
mu=sum(weights)/8;second=(2*sum(weights)**2-sum(w*w for w in weights))/64
assert mu==Q(3,2) and second==Q(17,4) and second-mu**2==2
print(dict(register_exact_paths=regs,rank_profile=ranks,terminal_moments=[str(mu),str(second)],weight_margin='pass',cap_margin='pass'))
