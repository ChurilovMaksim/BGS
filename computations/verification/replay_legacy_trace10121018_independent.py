if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, combinations
from math import factorial
# Exact signs and finite count arithmetic independent of JS.
p=41
for n in range(1,9):
 N=p**n; T=5*N//p
 # count by valuation, zero treated separately
 counts=[T//p**j-max(1,T//p**(j+1)) for j in range(n)]
 assert sum(counts)+1==T
 assert sum((8*(j+1))*c for j,c in enumerate(counts))+8*n+1==N
 assert sum((8*(j+1))*(8*(j+1)-1)*c for j,c in enumerate(counts))+(8*n+1)*8*n==F(37,5)*(N-1)
cs=[F(1345,10**12),F(353,10**9),F(965,10**7)]
for n,c in zip((30,31,32),cs):
 N=p**n
 upper=F(37,5)*(1-F(1,N))+8*(8*n+1)*c/(1-F(1,500))
 lower=F(280,41)-14*c/(F(5,820)/F(22,7))
 assert upper<F('7.598802') and lower>F('6.1329')
 for j in (0,1):
  P=p**(j+1)
  dates=[k for k in range(P) if abs(10*k-3*P)<P//2+1 and 4*P-8*abs(10*k-3*P)>0 and (j==0 or k%p)]
  assert len(dates)==(4 if j==0 else 164)
assert F(8,3)-F('1.782755709')+F('.004712675')>F('.8886')
assert F(8,3)-F('1.310322675')>F('1.3563')
assert F(8,3)*(1-F(7,800)**2/2)-F(292,199)>F('1.19')
assert F(8,3)-F('.214')*F('2.081')-F('2.06')>F('.16')
assert F('1.32')-F('.214')*F('2.081')>F('.87')
for raw,h,r,c in zip(map(F,['21.72712406','21.72481347','21.14292525']),map(F,['.00874','2.459','13.728']),map(F,['21.718','19.265','7.4149']),map(F,['19.638','17.185','5.3349'])):
 assert raw-h>r and raw-h-F('2.08')>c
# exact Möbius coefficients on realized marks and supports, exhaustive binary words small.
def check_sieve(m,L,R):
 positions=range(2*m)
 full=(1<<(2*m))-1
 tested=0
 masks=[]
 for i,j in product(range(m), repeat=2):
  e=[((i+a)%m,(j+a)%m) for a in range(L)]
  pre=((i-1)%m,(j-1)%m)
  mask=sum(1<<a for a in set([a for a,b in e]+[m+b for a,b in e]+[pre[0],m+pre[1]]))
  masks.append((e,pre,mask))
 for a,b in product(range(1<<m),repeat=2):
  valid=[(e,s) for e,(i,j),s in masks if ((a>>i)^(b>>j))&1 and all(((a>>i)^(b>>j))&1==0 for i,j in e)]
  if not valid: continue
  def isbad(e,f):
   return max(len(set(i for i,j in e)&set(i for i,j in f)),len(set(j for i,j in e)&set(j for i,j in f)))>=R
  bad=[s|t for (e,s),(f,t) in combinations(valid,2) if isbad(e,f)]
  good=[]
  for k in range(1,len(valid)+1):
   if k>m//(L-R+1): break
   for fam in combinations(valid,k):
    if any(isbad(e,f) for (e,s),(f,t) in combinations(fam,2)): continue
    S=0
    for e,s in fam: S|=s
    good.append((S,(-1)**(k+1)))
  h=[]
  for T in range(full+1):
   h.append(int(any(s&T==s for e,s in valid))-sum(sign for s,sign in good if s&T==s))
  f=h[:]
  for i in positions:
   for S in range(full+1):
    if S>>i&1: f[S]-=f[S^(1<<i)]
  for S,c in enumerate(f):
   if c:
    assert any(t&S==t for t in bad)
    union=0
    for e,s in valid:
     if s&S==s: union|=s
    assert union==S
  tested+=1
 return tested
for m,L,R in [(3,2,1),(4,2,1),(4,3,1),(5,3,1),(5,3,2)]:
 print('sieve exact binary words',m,L,R,check_sieve(m,L,R))
print('all independent rational guards passed')
