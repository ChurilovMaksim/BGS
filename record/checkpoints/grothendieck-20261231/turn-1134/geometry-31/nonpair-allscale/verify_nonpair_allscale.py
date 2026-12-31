import numpy as np,json
from fractions import Fraction as F
rng=np.random.default_rng(411264)
# Actual fixed corner arithmetic: any common parameter has same paired differences under all cat clocks.
L=np.array([[3,2],[4,3]],dtype=object);Li=np.array([[3,-2],[-4,3]],dtype=object);corn=np.array([[F(0),F(0)],[F(1,2),F(0)],[F(0),F(1,2)],[F(1,2),F(1,2)]],dtype=object)
center=lambda v: np.array([x-(x.numerator//x.denominator) for x in v],dtype=object)
clock=0
for _ in range(50):
 common=np.array([F(int(rng.integers(-10000,10000)),10007),F(int(rng.integers(-10000,10000)),10007)],dtype=object)
 for T in [L,Li]:
  pcs=[center(x+common) for x in corn]
  for j in range(20):
   assert all(x==0 for x in center(pcs[0]-pcs[1]-pcs[2]+pcs[3]))
   for i in range(4):
    for k in range(i):assert np.array_equal(center(pcs[i]-pcs[k]),center(corn[i]-corn[k]))
   pcs=[center(T@x) for x in pcs];clock+=1
# Exact model power-scale curve and fixed fastest strip exponent; synthetic q not numerical literal coefficients.
q=np.array([1.01,1.005,.997,.99]);s=np.argmax(q);f=np.argmin(q);q2=np.sort(q)[1]
curve=0;worst=0
for lr in [2,5,10,20,40,80,150]:
 r=10.**(-lr)
 for t in [-1,-.8,-.4,.15,.6,1]:
  z=np.sign(t*r)*abs(t*r)**q[s];u=np.sign(z)*abs(z)**(1/q)
  assert abs(u[s]/r-t)<1e-12
  assert max(abs(u[np.arange(4)!=s]))<=r**min(q[s]/q[np.arange(4)!=s])*(1+1e-12);curve+=1
  if lr==150:worst=max(worst,max(abs(u[np.arange(4)!=s]))/r)
eta=(q2-q[f])/(4*q2);assert q2*(.5-eta)>q[f]/2;assert .55>q[f]/2
# Actual finite Weyl vector and all six pair densities; exact product Bell basis arithmetic.
rank=0;maxflat=0;maxpair=0;wrong=0
for N in [5,7,9,11]:
 Ds=[(a,b) for a,b in [(1,0),(0,1),(1,1),(2,0),(-1,1)]];M=len(Ds)
 Ws=[]
 for a,b in Ds:
  W=np.zeros((N,N),complex)
  for j in range(N):W[j,(j+a)%N]=np.exp(2j*np.pi*b*(j+a/2)/N)
  Ws.append(W/np.sqrt(N))
 X=sum(np.einsum('ij,kl->ijkl',W,W) for W in Ws)/np.sqrt(M);assert np.isclose(np.linalg.norm(X),1)
 for i in range(4):
  A=np.moveaxis(X,i,0).reshape(N,-1);err=np.linalg.norm(A@A.conj().T-np.eye(N)/N);assert err<1e-12;maxflat=max(maxflat,err)
 for i,j in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
  k,l=[t for t in range(4) if t not in [i,j]];A=X.transpose(i,j,k,l).reshape(N*N,N*N);eig=np.linalg.norm(A,2)**2
  bound=1/M if (i,j) in [(0,1),(2,3)] else M/N**2
  assert eig<=bound+1e-12;maxpair=max(maxpair,eig/bound);rank+=1
  if (i,j) in [(0,1),(2,3)]:assert np.isclose(eig,1/M)
# Balanced box identities and slow spectator volume estimate in toy monotone family.
box=0
for _ in range(500):
 h=1e-5;Ap=np.exp(rng.uniform(1,8,4));Am=np.exp(rng.uniform(1,8,4));S=np.sqrt(h*Ap*Am);r=S/Ap;s=S/Am
 assert np.max(abs(r*s-h))<1e-14;assert np.max(abs(r*Ap-s*Am))<1e-14;box+=1
print(json.dumps(dict(fixed_corner_all_signed_clock_controls=clock,common_shift_curve_power_controls=curve,slow_line_max_relative_distance_at_r1e_150=worst,finite_Weyl_pair_marginal_checks=rank,max_one_leg_flatness_error=maxflat,max_pair_bound_ratio=maxpair,balanced_box_controls=box)))
