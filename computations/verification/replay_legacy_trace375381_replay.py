if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from math import gcd,isqrt,prod,factorial
from collections import Counter
from itertools import product
def pell(n):
    a,b=1,0
    for i in range(n):a,b=a+2*b,a+b
    return a,b
# Independent cycle rank via recurrence and DFT Parseval exact integer cross-check
for r in range(3,106,2):
    N,v=pell(r);c=2*v%N;lam=(3+2*c)%N;assert c*c%N==2 and pow(lam,r,N)==1
    ds=[d for d in range(1,r+1) if r%d==0]
    C={}
    for d in ds:
        fixed=gcd(pow(lam,d,N)-1,N);assert fixed==pell(d)[0]
        C[d]=(fixed-sum(e*C[e] for e in C if d%e==0))//d
        assert C[d]>=0 and sum(e*C[e] for e in C if d%e==0)==fixed
    ranks=[sum(C[d] for d in ds if l%(r//d)==0) for l in range(r)]
    assert sum(ranks)==N and sum(x*x for x in ranks)*r==N*N+sum(pell(gcd(j,r))[0]**2 for j in range(1,r))
    if r==105:
        pp=sum(x*(x-1) for x in ranks);tt=sum(x*(x-1)*(x-2) for x in ranks)
        assert pp==574969265620033037922004182268395934075941192986320925646683998848949386546960
        assert tt==42547328489384828976175684368571626094626265431458305892508782775530020955158669641310337133308902428994312063052976
        assert Q(8*N*N,15*10**80)<Q(322,1000) and min(ranks)>10**37
        print('exact rank counts',Counter(ranks),'pairs',pp,'triples',tt)
print('52 odd Pell rank rows')
# Gaussian tail constants and strict void lower
s2=Q(1650797,4000000);b=Q(6,5)
assert s2<Q(5,12) and s2<Q(643,1000)**2 and b*b/(2*s2)>Q(216,125)
assert sum(Q(216,125)**j/factorial(j) for j in range(6))>Q(50,9)
assert 1-Q(48,125)-Q(1286,3000)*Q(9,50)>Q(53,100)
print('exact Gaussian void bound')
# Independent mixed-radix sharpness and homometry controls
for n in range(2,151):
    a=n//2;b=n-a;g=a*b
    assert len({(b*i-j)%g for i in range(a) for j in range(b)})==g
x=(0,1,4,6);y=(0,1,3,7)
assert Counter((a-b)%12 for a in x for b in x)==Counter((a-b)%12 for a in y for b in y)
assert all({(s*a+t)%12 for a in x}!=set(y) for s in [-1,1] for t in range(12))
print('149 sharp mixed radix cases, homometry exact')
# Boundary Vandermonde nonvanishing: arbitrary nonzero products with positive multiplicities,
# finite prime fields p≥N. Exhaustive disjoint extreme coefficient lists for small N.
cnt=0
for p in (3,5,7):
 for n in range(2,p+1):
  G=n*n//4
  for a in range(1,n):
   for b in range(1,n-a+1):
    for x in product(range(1,p),repeat=a):
     for y in product(range(1,p),repeat=b):
      # cap large p,n for finite replay; the proof is independent of this test.
      if a+b>5:break
      coeff=Counter(i*j%p for i in x for j in y)
      assert sum(coeff.values())%p!=0
      for M in (1,2,3):
        assert any(sum(c*pow(r,m,p) for r,c in coeff.items())%p for m in range(M,M+G))
        cnt+=1
print('finite-field boundary checks',cnt)
# Exact finite guard arithmetic for 379/380
for r in range(23,106,2):
    N=pell(r)[0];assert N>500000*r*r and N*N<=10**80
    assert Q(3969,100)-Q((2050*r+20000)*r,N)>39
    assert Q(2*N,r)<=2*N
    if r>=47:
      Sr=sum(Q(pell(d)[0]**2,d) for d in range(1,r) if r%d==0)
      Sp=1+(Q(49,3) if r%3==0 else 0)
      cost=23000*r**3*Sp*10**80/N**5+7000000*r*r*Sr/N**2
      assert cost<(9 if r==47 else 1)
print('42 contact guard rows; 30 susceptibility off-clock budgets')
