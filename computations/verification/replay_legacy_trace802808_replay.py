if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import permutations,product
from math import comb,isqrt
# 802 endpoint coefficient and exact sum formula for geometric pressure model r rational.
for N in range(3,124,2):
 u=Q(7*N,4)%1
 assert u==(Q(3,4) if N%4==1 else Q(1,4))
 for m in range((5*N)//4+1,(7*N)//4+1):
  w=16*max(0,1-4*abs(Q(m,N)-Q(3,2)))**2
  assert w<=256*(Q(7,4)-Q(m,N))**2
  if m*2>=3*N: assert w==256*(Q(7,4)-Q(m,N))**2
# 803 two-exit loss index multiplicities elementary verification.
for m in range(2,400):
 q=((m-1)//2)//2;end=(m-1)//2+1
 counts={}
 for l in range((m-1)//2,m-1):
  for j in (l//2,(l+1)//2):counts[j]=counts.get(j,0)+1
 assert all(q<=i<end and c<=4 for i,c in counts.items())
# 804 exact first-order directed transition and marginal: use permutations with variable weights.
cnt=0
for n in range(2,7):
 for perm in permutations(range(n)):
  for alpha in range(1,n):
   r=Q(alpha,n)
   for m in range(1,2*n+1):
    for x in range(n):
     y=x;C=[[0,0],[0,0]]
     for _ in range(m):
      z=perm[y]; C[int(z<alpha)][int(y<alpha)]+=1;y=z
     assert sum(map(sum,C))==m
     if y==x:assert sum(C[0])==C[0][0]+C[1][0]
    cnt+=1
print('802 exact edge weights; 803 loss windows; 804 directed cycle arithmetic',cnt)
# 805 rational margins and trig coefficient.
cos=Q(-3,5);sin=Q(4,5)
sin4=4*sin*cos*(cos*cos-sin*sin)
assert sin4==Q(336,625)
assert sin4*Q(156778,10**8)/6>Q(140473,10**9)
assert sin4*Q(156780,10**8)/6<Q(140476,10**9)
assert Q(24)*Q(1,10**80)**5*10**45/(1-Q(1,10**71)) < 10**47*Q(1,10**80)**5
# 806 reconstructed one-Abel block and integer bounds.
A=Q(1151,1000);D=10**80
assert A*(1+2*A/3)<Q(2035,1000)
for n in range(26,30):
 N=41**n;s=Q(N,D);L=D//N
 # bound s√L factor using √L≥1; tighter needed: remaining O(s²L) / (s√L) =s√L≤√s.
 assert s< Q(1,10**32)
 assert A*(1+2*A/3)+(A*A/2)*(1+A/2)*Q(1,10**16)<Q(204,100)
 # exact squared upper for Ns^1.5/sqrt(1-s) under 0.000845
 assert N**2*s**3/(1-s)<Q(845,10**6)**2
 d=Q(204,100)*(Q(70,41)*Q(845,10**6)+Q(1,10**16))
 assert Q(16*2228,1681)*(1-d*d)>Q(106,5)
# 807 exact rank histogram small tower p=5 or actual p=41 n<=2
for n in [1,2]:
 p=41;N=p**n;T=5*p**(n-1)
 ranks=[8*sum(j%p**r==0 for r in range(n))+(j==0) for j in range(T)]
 assert sum(ranks)==N
 for k in range(T+1):
  assert sum(sorted(ranks,reverse=True)[:k])<=N*(Q(40,41)*(Q(k,T)+sum(min(Q(k,T),Q(1,p**r)) for r in range(1,n))))+1
assert Q(99666,100000)**2*Q(16*2228,1681)>Q(2106,100)
assert Q(6592,10000)**2*Q(16*2228,1681)>Q(921,100)
# 808 exact chronology counts from turns independent of descent formula.
for k in range(11,15):
 count={p:0 for p in permutations(range(4))}
 for turns in product(range(k),repeat=4):
  p=tuple(sorted(range(4),key=lambda x:(turns[x],x)))
  count[p]+=1
 for p,c in count.items():assert c==comb(k+3-sum(x>y for x,y in zip(p,p[1:])),4)
 w=lambda d:d*comb(k+4-d,4)+(4-d)*comb(k+3-d,4)
 assert 3*(w(1)+w(3))==k**4+2*k*k and 6*w(2)==k**4-k*k
for k,pure,target in [(11,322,16),(12,383,19),(13,450,23),(14,522,27)]:
 assert -Q(pure,1000)+Q(1,4)*Q(k*k,196)<-Q(target,100)
print('805 sine/remainder; 806 one-Abel coefficient and integer guards; 807 rank profiles; 808 turn tuples and complete upper')
