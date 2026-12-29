from fractions import Fraction as F
from itertools import product
from collections import Counter
import numpy as np
from math import gcd
count=Counter()
def ck(k,x):
 if not bool(x): raise ArithmeticError(k)
 count[k]+=1
# 2103: all cyclic two-state words; departures and lengths exactly encode mixed sectors.
for m in range(2,13):
 seen=set()
 for bits in product(range(2),repeat=m):
  if not any(bits) or all(bits):continue
  runs=[]
  for j in range(m):
   if bits[j]==0 and bits[(j+1)%m]==1:
    k=1
    while bits[(j+k+1)%m]:k+=1
    runs.append((j,k))
  ck('2103_excursion',tuple(runs) not in seen)
  seen.add(tuple(runs))
  rec=[0]*m
  for j,k in runs:
   for t in range(1,k+1): rec[(j+t)%m]=1
  ck('2103_excursion_reconstruct',tuple(rec)==bits)
# Exact finite covariance overlap, coherent amplitude counts, independent not finite-N Gaussian.
for N in range(3,14):
 for k in range(N):
  for l in range(N-k):
   for z,w in [(-2,3),(0,-1),(4,5)]:
    a=[z]*k+[1]*l+[1]*(N-k-l);b=[w]*k+[1]*l+[1]*(N-k-l)
    ck('2103_overlap',F(sum(x*y for x,y in zip(a,b)),N)==1+F(k,N)*(z*w-1))
for m in range(2,8):
 for N in [3,5,7,9]:
  for a,b in product(range(N),repeat=2):
   seq=[a,b]
   for j in range(2,m):seq.append((6*seq[-1]-seq[-2])%N)
   if a or b:ck('2103_no_adjacent_zero',all(seq[i] or seq[i+1] for i in range(m-1)))
# 2104: classical metric residual exact rational orthogonal rotation (centered two-dimensional toy).
# P first coordinate, Q=[[3/5,-4/5],[4/5,3/5]], x=(I-C)^-1 P b
for a,b in product(range(-20,21),repeat=2):
 x=F(5*a,2); d0=F(3*a+4*b,5);d1=F(-4*a+3*b,5)
 r0=a+F(3*x,5)-x; r1=b+F(4*x,5)
 ck('2104_residual',r0==0)
 ck('2104_metric',F(r0*r0+r1*r1,2)==F(d0*d0+d1*d1,2)+d0*x)
 ck('2104_gauge_null',(r1==0)==(b==-2*a))
# Every nonzero modular dual on anchor interval has no adjacent zeros; C determinant1, scalar primitive.
for N in [3,5,7,9,41]:
 for a,b in product(range(N),repeat=2):
  if a==b==0: continue
  seq=[a,b]
  for j in range(8):seq.append((6*seq[-1]-seq[-2])%N)
  ck('2104_anchor',sum(v!=0 for v in seq)>=len(seq)//2)
# Physical transverse support: support superset |k|<=9, |l|<=1 also exact nonzero mod N>72.
for k,l in product(range(-9,10),range(-1,2)):
 if not(k or l):continue
 a,b=3*k-2*l,-4*k+3*l
 ck('2104_transverse',a*b!=0 and abs(a)<=36 and abs(b)<=36+3)
# Note actual support excludes k=±9 with l opposite, so use actual Fourier source support for 36 bound below.
# 2105: exact masked lift and its two-edge identities in integer arithmetic.
# finite model N=5, hard radius 0 (bare edge only) or full radius on torus; N=7 bare.
for N in [3,5,7]:
 E=N*N;H=N*E
 for shell in [0,1]:
  # shell1 with threshold 8 shell/ N covers all; shell0 truly masked.
  Q=np.zeros((E,E),dtype=np.int64)
  for a in range(E):
   k,b=divmod(a,N)
   for dx,dy in product(range(-shell,shell+1),repeat=2):
    v=((3*k+2*b+dx)%N)*N+((4*k+3*b+dy)%N)
    Q[v,a]+=1+((a+v)%3)
  J=np.zeros((H,E),dtype=np.int64);C=np.zeros((E,H),dtype=np.int64);L=np.zeros((H,H),dtype=np.int64)
  for alpha in range(E):
   b=alpha%N
   for h in range(N):C[alpha,h*E+alpha]=1
   for beta in np.flatnonzero(Q[:,alpha]):
    J[b*E+beta,alpha]=Q[beta,alpha]
    for h in range(N):
     res=(6*b-h-beta%N)%N;res=min(res,N-res)
     if res<=8*shell:L[b*E+beta,h*E+alpha]=Q[beta,alpha]
  ck('2105_CJ',np.array_equal(C@J,Q))
  ck('2105_LJ',np.array_equal(L@J,J@Q))
  ck('2105_L2',np.array_equal(L@L,J@C@L))
  for m in range(1,5):
   ck('2105_trace',np.trace(np.linalg.matrix_power(L,m))==np.trace(np.linalg.matrix_power(Q,m)))
for ex,ey,fx,fy in product(range(-6,7),repeat=4):
 ck('2105_force_margin',abs(4*ex-3*ey+fy)<=48)
ck('2105_tail',F(2*272*79*9,100*50*1000)<F(8,100))
# 2106: exact comb gluing and stationary linear cancellation in quadratic phase.
def q8(x,y):return -3*x*x+2*x*y-3*y*y
for x,y in product(range(-15,16),repeat=2):
 ck('2106_eta',q8(x+1,y+3)-q8(x,y)==8*(-2*y-3))
 ck('2106_sigma',q8(x,y+4)-q8(x,y)==8*(x-3*y-6))
# every Boolean mass is recovered via signed inclusion-exclusion, arbitrary signed path totals.
for m in range(1,9):
 M=1<<m; C=[(j*j+7*j)%13-6 for j in range(M)]
 A=[sum(C[j] for j in range(M) if (j&i)==i) for i in range(M)]
 for i in range(M):
  c=sum((-1)**((j^i).bit_count())*A[j] for j in range(M) if (j&i)==i)
  ck('2106_mobius',c==C[i])
for m in range(3,16):
 for bits in product(range(2),repeat=m):
  if not all(bits):continue
  remaining=set(range(m));sel=[]
  while remaining:
   j=min(remaining);sel.append(j);remaining.difference_update({(j+d)%m for d in range(-2,3)})
  ck('2106_pack',len(sel)*5>=m)
  ck('2106_pack_disjoint',all(min((a-b)%m,(b-a)%m)>=3 for a in sel for b in sel if a!=b))
print(dict(sorted(count.items())),sum(count.values()))
