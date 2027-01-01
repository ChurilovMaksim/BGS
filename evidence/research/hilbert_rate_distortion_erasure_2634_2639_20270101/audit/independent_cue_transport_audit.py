"""Finite checks independent of proof. Discrete determinantal controls are not CUE asymptotics."""
if not __debug__:
    raise RuntimeError("Run without -O or -OO; exact checks must not be disabled.")
import json,itertools,math,random
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.integrate import quad
from fractions import Fraction
rng=random.Random(813336)
rot=na=dy=vi=0
for N in range(2,13):
 for m in range(2,9):
  # Integer subgrid on unfolded circle; random phase crossing and rotation events exact rational.
  T=96*m;L=T//m
  for _ in range(8):
   X=[rng.randrange(T) for _ in range(N)];Y=[rng.randrange(T) for _ in range(N)] if _%3 else [0]*N
   D=np.array([[min(abs(x-y),T-abs(x-y)) for y in Y] for x in X]);ii,jj=linear_sum_assignment(D)
   def counts(x,b):return tuple(sum(1 for t in x if (t-b)%T//L==j) for j in range(m))
   dif=sum(sum(abs(a-b) for a,b in zip(counts(X,phase),counts(Y,phase))) for phase in range(L))
   assert dif<=2*sum(int(D[i,j]) for i,j in zip(ii,jj))
   # With integral events, a half-unit translated world samples all chambers & ties.
   ev={tuple(sum((((2*t+a)%(2*T))//(2*L)==j) for t in Y) for j in range(m)) for a in range(2*T)}
   assert len(ev)<=m*N;rot+=1
for N,M,m in [(3,12,3),(4,12,4),(5,12,3),(5,15,3)]:
 U=np.exp(2j*np.pi*np.arange(M)[:,None]*np.arange(N)/M)/math.sqrt(M)
 counts=[];w=[]
 for sel in itertools.combinations(range(M),N):
  A=U[list(sel),:];w.append(abs(np.linalg.det(A))**2)
  counts.append(np.bincount([i*m//M for i in sel],minlength=m))
 c=np.array(counts);p=np.array(w);assert abs(p.sum()-1)<1e-10
 for sign in [1,-1]:
  for th in range(-N,N+1):
   J=(sign*c>=th).astype(int);v=.5**J
   assert np.sum(p*np.prod(v,axis=1))<=np.prod(p@v)+1e-12
   na+=1
for N in (3,7,17,53,127):
 for m in (2,3,7,11):
  L=N/m;op=np.fromfunction(lambda i,j: L/N*np.exp(1j*np.pi*(i-j)*L/N)*np.sinc((i-j)*L/N),(N,N))
  var=np.trace(op).real-(abs(op)**2).sum()
  ker=lambda u:float((np.sinc(u)/np.sinc(u/N))**2)
  integ=2*quad(lambda u:min(u,L)*ker(u),0,N/2,points=list(np.arange(.5,N/2,.5))+[L] if L<N/2 else list(np.arange(.5,N/2,.5)),limit=1000)[0]
  assert abs(var-integ)<3e-10
  assert var>=sum(1/(j+1) for j in range(1,math.floor(L)))/math.pi**2-1e-12;vi+=1
for N in range(2,10):
 for t in range(80):
  x=np.sort(np.array(rng.sample(range(9000),N)))/9000*N+rng.randrange(-7,8)*N
  y=np.sort(np.array(rng.sample(range(9000),N)))/9000*N+rng.randrange(-7,8)*N
  def b(x):
   d=(x[:,None]-x[None,:])/N*np.pi; np.fill_diagonal(d,np.pi/2)
   return (1/np.tan(d)).sum(axis=1)*np.pi/N
  assert np.dot(x-y,b(x)-b(y))<1e-6;dy+=1
print(json.dumps(dict(exact_grid_rotations_and_mean_crossing=rot,discrete_DPP_NA_tails=na,independent_CUE_toeplitz_integral_variances=vi,ordered_lift_cot_drift_monotonicity=dy),indent=2))
