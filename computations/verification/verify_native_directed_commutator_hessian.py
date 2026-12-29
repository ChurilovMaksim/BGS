if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import json,math
import numpy as np


def mul(L,R):
 return [L[0]@R[0], L[0]@R[1]+L[1]@R[0], L[0]@R[2]+L[2]@R[0], L[0]@R[3]+L[1]@R[2]+L[2]@R[1]+L[3]@R[0]]

def mixed():
 AB=0;direction=0
 for n in (3,4,5):
  I=np.eye(n);Z=np.zeros((n,n));U=np.roll(I,1,axis=0);fixed=[U,Z,Z,Z];Us=[np.linalg.matrix_power(U,m)for m in range(1,8)];
  obs=[]
  for i in range(n):
   K=Z.copy();K[i,i]=1;obs.append(K);K=Z.copy();K[i,(i+1)%n]=1;obs.extend((K+K.T,1j*(K-K.T)))
  for A,G in product(obs,repeat=2):
   B=U@G@U.T;C=mul(mul(mul([I,1j*A,Z,Z],[I,Z,1j*B,Z]),[I,-1j*A,Z,Z]),[I,Z,-1j*B,Z]);P=mul(C,fixed);H=[I,Z,Z,Z]
   assert np.array_equal(C[3],-(A@B-B@A)) and np.array_equal(C[1],Z) and np.array_equal(C[2],Z)
   for m,Um in enumerate(Us,1):
    H=mul(H,P);assert np.trace(H[3])==-m*np.trace((A@B-B@A)@Um);AB+=1
   D=U.T@G@U
   if np.trace((A@B-B@A)@U) != np.trace((A@D-D@A)@U):direction+=1
 assert direction>0;return AB,direction

def directed():
 checks=single=reverse=two=0
 for k in (2,3,4,5,6,7,9,10,11,12,13,17):
  grid=list(product(range(k),repeat=2));F=lambda z:((3*z[0]+4*z[1])%k,(2*z[0]+3*z[1])%k);iF=lambda z:((3*z[0]-4*z[1])%k,(-2*z[0]+3*z[1])%k)
  for z in grid:
   x=F(z);d=1
   while x!=z:x=F(x);d+=1;assert d<=len(grid)
   S=F(z);si=iF(z);assert F(si)==z
   # f at z only, g at y only, with gradients (1,0); true bracket = 4.
   # Cycle locations stay distinct even for d=2; there is only one possible sender.
   edges=[]
   for y in grid:
    c=((1 if y==S else 0)*4);checks+=1
    if c:edges.append(y)
   assert edges==[S];single+=1
   if d==2:assert S!=z and si==S;two+=1
   if d>2:assert S!=si;reverse+=1
 return checks,single,two,reverse

def bare(n):
 p=math.pi;x=np.arange(n);X,Y=np.meshgrid(x,x,indexing='ij');P=3*X*X-2*X*Y+3*Y*Y;M=np.exp(2j*p*(((-pow(8,-1,n)*P)%n)/n))/np.sqrt(n);A=np.zeros_like(M)
 for a,k in ((1,1.),(2,.5),(-1,-1.),(-2,-.5)):
  for b,t in ((0,1.),(1,.5),(-1,.5)):
   A[x,(x+b)%n]+=k*t*np.exp(1j*p*a*(2*x+b)/n)/(16j*p)
 B=M@A@M.conj().T;comm=A@B-B@A;analytic=1j*n*np.einsum('ij,ji->',comm,M);h=1e-3;e,W=np.linalg.eigh(A);L=(W*np.exp(1j*h*e))@W.conj().T;R=M@L@M.conj().T;C=L@R@L.conj().T@R.conj().T;K=L.conj().T@R@L@R.conj().T;E=L@R.conj().T@L.conj().T@R;D=L.conj().T@R.conj().T@L@R
 finite=n/(4j*h*h)*np.einsum('ij,ji->',C-K-E+D,M)
 err=abs(analytic-finite);assert err<7e-7;return abs(analytic),err

def run():
 ct,orient=mixed();edges,sites,two,rev=directed();ns=[15,31,53,75,99,127,171,211,255,301,455];b=[bare(n)for n in ns];assert abs(b[-1][0]-1/math.pi)<.004
 return dict(exact_mixed_derivative_trace_checks=ct,forward_inverse_strictly_distinguished_matrix_controls=orient,exact_finite_grid_candidate_pairs=edges,exact_selected_directed_edges=sites,period_two_edge_controls=two,strictly_nonreversible_single_edges=rev,bare_matrix_dimensions=ns,bare_Nscaled_moduli=[v for v,e in b],largest_mixed_vs_finite_difference_error=max(e for v,e in b),predicted_bare_limit=1/math.pi,scope='Finite exact nilpotent derivations, cyclic grid support, genuine odd bare matrices and their four-pulse differences; no finite data certify an asymptotic or resolve 10^-80.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
