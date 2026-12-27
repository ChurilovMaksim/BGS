if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product
from fractions import Fraction as Q
from collections import Counter
# Exact primitive period-three cycles and Galois orbit sizes.
N=14
L=lambda x:((3*x[0]-4*x[1])%N,(-2*x[0]+3*x[1])%N)
C=set()
for x in product(range(N),repeat=2):
 y=L(x);z=L(y);assert L(z)==x
 if y!=x:C.add(tuple(sorted((x,y,z))))
assert len(C)==64
G=[1,5,9,13,17,25];sizes=[]
while C:
 c=next(iter(C))
 orbit={tuple(sorted(((u*x)%N,(u*y)%N) for x,y in c)) for u in G}
 assert orbit<=C;C-=orbit;sizes.append(len(orbit))
assert Counter(sizes)==Counter({2:8,6:8})
# Exact bound arithmetic for Wasserstein, Hausdorff, rare count.
H=988262412017910382020;T=1444718218401751401070721
K=H//146;Kt=T//128
assert Q(560,K)+Q(1,10**69)<Q(1,10**16)
assert Q(5520,K)+Q(1,10**69)<Q(1,10**15)
assert Q(140,Kt)+Q(1,10**69)<Q(13,10**21)
assert Q(3810,Kt)+Q(1,10**69)<Q(4,10**19)
assert Q(1733,1000)**2>3
assert Q(1733*56,1000*K)+Q(1,10**69)<Q(144,10**19)
assert Q(1733*552,1000*K)+Q(1,10**69)<Q(142,10**18)
eps=Q(25**16,31*24**31);n=(T//2)//16
assert 34300*Q(24,n)+2*eps+175*Q(1,10**69)<Q(2,10**17)
for dim,h,k,w,lo,hi in [(64,T,Kt,Q(1,10**18),Q(9942,10000),Q(10057,10000)),(73,H,K,Q(1,10**15),Q(9890,10000),Q(10109,10000))]:
 e=Q(1,k+1);B=(1+e/w)**dim;S=dim*2*e/(w+e)
 eta=Q((2*k+1)**dim*10**1680,28*10**3120*h)
 assert lo<B*(1-S-eta*(1+S))<B*(1+eta)<hi
# Exact Fejer squared kernel normalizations using finite triangle coefficients.
fejer=0
for k in range(2,100):
 f={j:Q(k-abs(j),k) for j in range(-k+1,k)}
 s=sum(v*v for v in f.values());p=sum(v*f.get(j-1,0) for j,v in f.items())
 assert s==Q(2*k*k+1,3*k) and p/s==1-Q(3,2*k*k+1);fejer+=1
# Exact Pell index constraints for lacunary survivors.
u=[0,1]
for j in range(1,40):u.append(6*u[-1]-u[-2])
checks=0
for j in range(1,40):
 assert (3*u[j]-u[j-1])%2==1
 for a in range(1,10):
  # Example no index beyond the current one as u sequence increases.
  q=[(k,v) for k,v in enumerate(u[1:],1) if a*u[j]%v==0 and a*u[j]//v<=9]
  if a==1 and j>=3:assert q==[(j,u[j])]
  checks+=1
print(dict(galois_orbits=sorted(sizes),exact_fejer_moments=fejer,pell_modes=checks,rare_and_wasserstein_margins='pass'))
