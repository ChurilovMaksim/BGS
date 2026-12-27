if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations
p=41
s=F(8,p**3-1)
mass=F(1,5)-s
assert F(8,3)*mass==F(4592,8615)
assert 4*mass-F(8,3)*mass==F(2296,8615)
k,k2=F(81,500),F(179,500)
eta=(k2+2*k*k)/(1-k*k)
lam=2*(1-k)/((1+k)*(1+eta))
assert eta<1 and lam>1
print('852 constants',mass,F(8,3)*mass,4*mass-F(8,3)*mass,'855',eta,lam)
n=0
for q in range(2,8):
 for a in permutations(range(q)):
  for i in range(q):
   for j in range(i+1,q):
    b=list(a); b[i],b[j]=b[j],b[i]
    for l in range(q):
     target=[(r+l)%q for r in range(q)]
     x=sum(a[r]==target[r] for r in range(q)); y=sum(b[r]==target[r] for r in range(q))
     if x!=y:continue
     merge=lambda z: min(a[i],a[j]) if z in (a[i],a[j]) else z
     c=sum(merge(a[r])==merge(target[r]) for r in range(q))
     assert c==x,(q,a,i,j,l,x,c)
     n+=1
print('856 equal-cost merger checks',n)
for N in [41**n for n in range(1,11)]:
 phases=[F(0),F(-1,4),F(-3,2),F(-13,4)]
 assert (F(1,4)+N*phases[1])%1==0
 assert (F(1,4)+N*phases[3])%1==0
 assert (N*(phases[0]-phases[2]))%1==F(1,2)
print('857 exact phase checks 30')
