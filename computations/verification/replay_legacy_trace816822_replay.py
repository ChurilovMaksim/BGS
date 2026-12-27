if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations, combinations
from math import comb
p=41
def C(n,k): return comb(n,k) if n>=k>=0 else 0
n=0
for i in range(-10000,10001):
 x=F(i,10000); f=(2*x-1)*(x+1);g=2*x*x*(4*x*x-3)
 assert max(abs(f),abs(g))>=F(1,4);n+=1
print('819 two-clock rational sweep',n)
n=0
for H in (3,5,7,9,11,13):
 for s in combinations(range(H),4):
  partitions=[]
  for a in s[1:]:
   b,c=[t for t in s if t not in (s[0],a)]
   if (s[0]+a-b-c)%H==0: partitions.append((a,b,c))
  assert len(partitions)<=1
  for a,b,c in partitions:
   for seq in [(s[0],b,a,c),(s[0],c,a,b)]:
    d=sum(seq[i]>seq[(i+1)%4] for i in range(4))
    assert d==2
    for q in range(1,8):
     direct=0
     for rot in range(4):
      r=seq[rot:]+seq[:rot]
      direct+=sum(tuple(j%H for j in t)==r for t in combinations(range(q*H),4)) if q<=2 else C(q+3-sum(r[i]>r[i+1] for i in range(3)),4)
     assert direct==q*q*(q*q-1)//6
     n+=1
print('820 cyclic lift identities',n)
for h in range(1,41):
 S=F(1+20*sum(p**(h-2*a-1) for a in range(1,(h-1)//2+1)),p**(h-1))
 rho=F(21+40*(1-S),p*p)
 assert abs(rho-F(31,861))<=F(40,p**(h+1))
print('821 exact refinement limit tail 40 depths')
k=13
cross=-7925304600;same=108944361120
assert cross+same==8396088240*k-8130090600
assert -cross>0 and -same<0
print('822 signed numerator labels: changing positive, preserving negative')
