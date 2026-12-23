from itertools import product
from random import Random
I=(1,0,0,1)
def mul(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def add(x,y,t=1):return tuple(a+t*b for a,b in zip(x,y))
def compositions(n,k,minimum):
 if k==1:
  if n>=minimum:yield(n,)
  return
 for j in range(minimum,n-minimum*(k-1)+1):
  for tail in compositions(n-j,k-1,minimum):yield (j,)+tail
def run(W,w,L,k):
 m=len(w); M=m-k*L
 U=(0,0,0,0)
 for v in W:U=add(U,v)
 Pow=[I]
 for j in range(M):Pow.append(mul(U,Pow[-1]))
 blocks={(u,i):I for u in range(1,k+1) for i in range(m)}
 for (u,i),B in blocks.items():
  for j in range(u*L):B=mul(W[w[(i+j)%m]],B)
  blocks[u,i]=B
 g={(i,j):(I if not j else mul(add(U,W[w[(i-1)%m]],-1),Pow[j-1])) for i in range(m) for j in range(M+1)}
 P={};filtered=unfiltered=0
 for a in range(1,k+1):
  p=0
  for u in compositions(k,a,1):
   for j in compositions(M,a,0):
    for i in product(range(m),repeat=a):
     Z=I
     for b in range(a):Z=mul(mul(blocks[u[b],i[b]],g[i[b],j[b]]),Z)
     val=Z[0]+Z[3];p+=val
     if a==k and all(j[b]>0 or i[b]!=(i[b-1]+L)%m for b in range(a)):
      filtered+=val
  P[a]=p
 from fractions import Fraction
 left=sum(Fraction((-1)**a*m*v,a) for a,v in P.items())
 right=Fraction((-1)**k*m*filtered,k)
 if left != right or left.denominator != 1:
  raise RuntimeError((W,w,L,k,P,left,right))
 return left,P
rng=Random(6200914)
tests=0; nontrivial=0
for m,L in [(5,1),(7,2),(8,2),(9,2),(10,3)]:
 for _ in range(6):
  W=[tuple(rng.randint(-2,2) for _ in range(4)) for i in range(3)]
  w=[rng.randrange(3) for _ in range(m)]
  for k in range(1,min(4,(m-1)//L)+1):
   a,p=run(W,w,L,k);tests+=1; nontrivial+=int(k>1 and sum(v!=0 for v in p.values())>1)
print(f'Exact noncommuting fusion checks: {tests} passed, {nontrivial} have multiple nonzero restart orders')

# Compare exact conditional zeroth and first moments for every free-clock residue.
from collections import Counter
from math import gcd
orders = tuple((k, 100-7*k, gcd(k, 100)) for k in range(2, 15))
mass = Counter({0: 1})
for _, P, g in orders:
    Q = P//g
    for shifts in (range(Q), range(1-Q, 1)):
        updated = Counter()
        for z, count in mass.items():
            for d in shifts:
                updated[z+d] += count
        mass = updated
def clock_certificate():
    total_mass = sum(mass.values())*100
    checks = 0
    for k, P, _g in orders:
        amount = [0]*P
        moment = [0]*P
        for a in range(100):
            L = (7*a+99)//100
            correction = 100*L-7*a
            for z, count in mass.items():
                for B, weight in ((0, 100-correction), (-1, correction)):
                    M = (a-k*L-k*(z+B)) % P
                    amount[M] += count*weight
                    moment[M] += count*weight*(100*(z+B)+correction)
        for M in range(P):
            if amount[M]*P != 100*total_mass or moment[M] != 0:
                raise RuntimeError(f'free-clock moment mismatch: {k=}, {M=}')
            checks += 1
    print(f'Exact cutoff zeroth/first moment checks: {checks} passed')
clock_certificate()
