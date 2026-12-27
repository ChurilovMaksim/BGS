if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from math import isqrt,comb
from itertools import product
# 823/824 weighted kernel and degree guard
for N in range(3,200,2):
 w={m:16*max(0,1-4*abs(Q(m,N)-Q(3,2)))**2 for m in range(N,2*N+1)}
 assert sum(w.values())<=Q(8,3)*N
 assert sum(m*v for m,v in w.items())==Q(3,2)*N*sum(w.values())
 a={m:m*v for m,v in w.items()}
 assert sum(abs(a.get(m+1,0)-2*a.get(m,0)+a.get(m-1,0)) for m in range(N-1,2*N+2))<=768
for J in range(1,9):
 for k in range(1,6):
  for n in range(0,5):
   assert all((sum(js)+n*(J+1))//(J+1)*k>=sum(a+1 for a in js) for js in product(range(k),repeat=n))
# 825 final sphere guard using outward decimal bounds
eps=Q(91,10000);d=Q(21381,10**6)
assert Q(206,1000)**2>2*d-d*d
upper=1-(1-d)*(1-eps*eps/2)+eps*Q(206,1000)+Q(37449+7438,10**6)+Q(6804,10**6)+Q(115,10**27)
assert upper<Q(751,10000)
# 826 Hensel order and tile induction arithmetic
assert pow(5,20,41)==1 and all(pow(5,j,41)!=1 for j in range(1,20))
assert pow(5,20,41**2)==1+7*41
for Q0 in [41**i for i in range(1,10)]:
 for s in range(8):
  for m in range(8,16):
   assert 2*Q0-9>Q0+14
   assert 3*Q0-32>2*Q0-2-s and 2*Q0-31>m and Q0-30>-s
   assert Q0-1-s-m>0
# exact half-grid formula on 41-power residue
for N in range(5,400,4):
 w=[16*max(0,1-4*abs(Q(m,N)-Q(3,2)))**2 for m in range(N,2*N+1)]
 assert sum(w)/N==Q(8,3)-Q(32,3*N*N)+Q(8,N**3)
# 827 invariant Gaussian algebra relation on Fourier d
import sympy as sy
k,l=sy.symbols('k l');lam=3+2*sy.sqrt(2)
gamma=sy.Matrix([k-3*l/4,l/4]);Ai=sy.Matrix([[1,1/lam],[1/lam,1]])/sy.sqrt(2)
assert sy.simplify((gamma.T*Ai*gamma)[0]+4*gamma[0]*gamma[1]-(k*k-l*l/2)/sy.sqrt(2))==0
# 828 residue projection, paired half-open cells on exact grids
cnt=0
for N in range(3,60,2):
 for phase in range(0,4*N):
  x=Q(phase,4*N)
  for c in [Q(0),Q(1,8*N),Q(5,7*N)]:
   hit=0
   for j in range(N):
    for h in [Q(0),Q(1,2*N)]:
     delta=(x-c-Q(j,N)-h+Q(1,4*N))%1
     hit+=delta<Q(1,2*N)
   assert hit==1;cnt+=1
# 829 strict gap and CUE comparisons
beta=Q(153,200);L=beta**2/2-beta**4/24
assert L>Q(751,10000)/Q(27,100) and L>Q(1,10)/Q(36,100)
assert beta*Q(41,5)/(4*Q(314159,100000))<Q(1,2)
assert Q(73,100)-Q(20,41)>Q(24219,100000)
assert 2*Q(73,100)-Q(40,41)>Q(48439,100000)
assert Q(314160,100000)**2/72<Q(13712,100000)
assert Q(1,2)-Q(314160,100000)**2/144>Q(43144,100000)
print('823/824 kernel and degree; 825 sphere; 826 arithmetic and exact plateau; 827 Gaussian; 828 exact tile',cnt,'; 829 gap guards')
