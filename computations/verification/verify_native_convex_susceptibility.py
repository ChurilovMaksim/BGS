"""Finite midpoint/Jensen W6 identity; exact arbitrary spectral powers and a
biased noncentral adjoint ensemble whose actual covariance is whitened."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
from itertools import permutations, product
from math import floor,ceil
import numpy as np, random, json
rng=random.Random(8264315); ct=Counter()
def v(t):return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
def lerp(values,N,t):
 u=N*t;j=floor(u);return (1-u+j)*values[j]+(u-j)*values[j+1]
def area(values,N,a,b):
 nodes=[a]+[Q(j,N) for j in range(floor(N*a)+1,ceil(N*b))]+[b]
 return sum((y-x)*(lerp(values,N,x)+lerp(values,N,y))/2 for x,y in zip(nodes,nodes[1:]))
for N in list(range(3,65))+[81,99,127,164,201,257]:
 D=N*N-1; J=ceil(7*N/4)+3
 for kind in range(4):
  if kind==0: A=[rng.randrange(10*N+1) for i in range(J)]
  elif kind==1: A=[N*N*(j%N==0) for j in range(J)]
  elif kind==2: A=[N*N]*J
  else:
   ns=[0]*4
   for _ in range(N):ns[rng.randrange(4)]+=1
   ls=[1,1j,-1,-1j];A=[round(abs(sum(ns[i]*ls[(j*i)%4] for i in range(4)))**2) for j in range(J)]
  A[0]=N*N
  vals=[Q(0),Q(N,D)]
  for j in range(1,J-1):vals.append(2*vals[-1]-vals[-2]+Q(2*A[j],D*N))
  for j in range(1,J):
   assert vals[j]==Q(j*N*N+2*sum((j-k)*A[k] for k in range(1,j)),D*N)
   ct['exact_curvature_and_positive_prefixes']+=1
  a,b,t=Q(5,4),Q(7,4),Q(3,2); g=2*area(vals,N,a,b)-lerp(vals,N,t)
  tar=sum(v(Q(m,N))*A[m] for m in range(1,J))/(N*N)
  assert Q(128*D,N*N)*g==tar and g>=0
  ct['exact_integrated_pins']+=1
  aff=[x+Q(71,5)-Q(11*j,N) for j,x in enumerate(vals)]
  assert 2*area(aff,N,a,b)-lerp(aff,N,t)==g;ct['affine_gauge_guards']+=1
  pure=[x-Q(j*j,D*N) for j,x in enumerate(vals)]
  gap0=2*area(pure,N,a,b)-lerp(pure,N,t)
  assert Q(128*D,N*N)*gap0==tar-sum(v(Q(m,N)) for m in range(1,J))/(N*N)
  ct['omitted_scalar_shift_guards']+=1
 # Every shell count by bins is at most three times diagonal bin-square sum.
 bins=[rng.randrange(N) for _ in range(N)]; ns=Counter(bins); d0=sum(a*a for a in ns.values())
 for b0 in range(N):assert sum(n*ns[(i+b0)%N] for i,n in ns.items())<=d0;ct['exact_bin_shift_guards']+=1
# Haar/Clifford exact depolarization in the traceless SU(2) adjoint, then a
# noncentral biased law to exercise the *centered* covariance square root.
O=[]
for p in permutations(range(3)):
 for signs in product([-1,1],repeat=3):
  R=np.zeros((3,3));R[range(3),p]=signs
  if np.linalg.det(R)>0:O.append(R)
O=np.array(O);D,N=3,2; b=np.sqrt(3)*O.reshape(24,9); w=np.arange(1,25,dtype=float);w/=sum(w);m=w@b
G=(b-m).T@(w[:,None]*(b-m)); e,P=np.linalg.eigh(G);B=(b-m)@(P*(1/np.sqrt(e)))@P.T
assert max(abs(w@B))<1e-13 and np.max(abs(B.T@(w[:,None]*B)-np.eye(9)))<1e-13
for (c0,s0) in [(0,1),(3/5,4/5),(5/13,12/13),(-7/25,24/25)]:
 U=np.array([[c0,-s0,0],[s0,c0,0],[0,0,1.]]);S=np.zeros((3,3));pow=np.eye(3)
 for j in range(1,31):
  S+=pow;pow=pow@U; c=S.T.reshape(-1)/np.sqrt(D*N)
  L=B@c+j/np.sqrt(D*N); norm=c@c+j*j/(D*N)
  assert np.isclose(w@(L*L),norm,rtol=2e-14,atol=5e-14);ct['noncentral_whitened_adjoint_energies']+=1
# Exact CUE benchmark curvature on W6 support and cutoff at one.
assert Q(128)*((Q(7,4)**3-Q(5,4)**3)/(3*Q(1,2))-Q(3,2)**2)==Q(8,3)
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
