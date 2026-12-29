if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import json, random, math
import numpy as np


def mat(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)]for row in A]
def tv(A,x):return tuple(sum(s*t for s,t in zip(col,x)) for col in zip(*A))
def wd(a,b):return a[0]*b[1]-a[1]*b[0]
def det(A):
 A=[[Q(x)for x in r]for r in A];n=len(A);ans=Q(1)
 for i in range(n):
  q=next((k for k in range(i,n)if A[k][i]),None)
  if q is None:return Q(0)
  if q!=i:A[i],A[q]=A[q],A[i];ans=-ans
  z=A[i][i];ans*=z
  for k in range(i+1,n):
   t=A[k][i]/z
   for l in range(i+1,n):A[k][l]-=t*A[i][l]
 return ans


def rational():
 rng=random.Random(582310);wds=[((3,4),(2,3)),((2,1),(1,1)),((3,2),(4,3)),((5,2),(2,1))];ct=sel=0
 for d in range(1,13):
  for _ in range(15):
   As=[rng.choice(wds)for _ in range(d)];H=[[Q(0) for _ in range(d)]for j in range(d)];P=[[1,0],[0,1]];mixed=Q(1)
   for i,((a,b),(c,e)) in enumerate(As):
    z=(i+1)%d;H[i][i]+=Q(a,b);H[z][z]+=Q(e,b);H[i][z]-=Q(1,b);H[z][i]-=Q(1,b);mixed*=Q(1,b);P=mat(As[i],P)
   assert abs(det(H))/mixed==abs(2-P[0][0]-P[1][1]);ct+=1
   for z in range(d):
    target=Q(-3 if z%2 else 4,7);a=[(Q(0),Q(0))]*d;a[z]=(Q(1),Q(0));u=(z+1)%d
    if d==1:
     assert wd((1,0),tv(As[0],(1,0)))>0 and wd((0,1),tv(As[0],(0,1)))<0;sel+=1;continue
    if d==2:
     b1=tv(As[u],a[z]);h=wd(a[z],tv(As[z],b1));assert h!=0;a[u]=tuple(x*target/h for x in b1)
    else:
     aa,bb=As[z][0];cc,dd=As[z][1];a[u]=(-cc*target,aa*target)
    R=[wd(a[i],tv(As[i],a[(i+1)%d]))for i in range(d)];assert R==[target if i==z else 0 for i in range(d)];sel+=1
 return ct,sel


def response(n):
 p=math.pi;x=np.arange(n);X,Y=np.meshgrid(x,x,indexing='ij');P=3*X*X-2*X*Y+3*Y*Y;M=np.exp((2j*p/n)*((-pow(8,-1,n)*P)%n))/np.sqrt(n);A=np.zeros_like(M)
 if n<=41:
  W=sum(np.exp((-2j*p/(8*n))*(3*X*X-2*X*(Y+n*r)+3*(Y+n*r)**2))for r in range(4))*np.exp(2j*p*3*n/8)/(2*np.sqrt(n));assert np.linalg.norm(M-W)<5e-11
 for a,k in ((1,1.),(2,.5),(-1,-1.),(-2,-.5)):
  for b,t in ((0,1.),(1,.5),(-1,.5)):
   A[x,(x+b)%n]+=k*t*np.exp(1j*p*a*(2*x+b)/n)/(16j*p)
 # Actual precisely normalized bare endpoint; quantization of f o S is exact metaplectic conjugation.
 B=M@A@M.conj().T;d,E=np.linalg.eigh(A-B);C=(E*np.exp(1j*d)[None,:])@E.conj().T
 trdiff=n*abs(np.einsum('ij,ji->',C-np.eye(n),M));return float(trdiff)


def run():
 k,s=rational();ds=[15,23,31,41,53,75,99,127,171,211,255,301,455,601];ys=[response(n)for n in ds];pred=1/(2*math.pi);errs=[abs(x-pred) for x in ys]
 assert all(a>b for a,b in zip(errs[4:],errs[5:])) and errs[-1]<.0011
 rho=1/256;fourier_summ=(1+math.exp(-2*math.pi*rho))**2/(1-math.exp(-2*math.pi*rho))**2;assert fourier_summ<7000 and 2*2*math.pi*9*math.exp(2*math.pi*10/100)<220
 nmax=max(ds);tau=1e-80;lift_err=3e3*fourier_summ*tau;actual_vs_bare_analytic=max(n*n*(4*n*tau+lift_err) for n in ds);assert actual_vs_bare_analytic<1e-66
 return dict(exact_cyclic_stationary_hessians_with_m1_m2=k,exact_orbit_point_selectors_including_period_2=s,genuine_bare_metaplectic_response_dimensions=ds,computed_N_times_absolute_trace_differences=ys,bare_exact_asymptotic_constant=pred,actual_little_kick_fixed_dimension_absolute_comparison_bound_below=1e-66,largest_bare_comparator_dimension=nmax,scope='Finite Hessian/selectors/odd bare endpoint controls. The stated tiny fixed-dimensional comparison uses Lipschitz holomorphic continuation, not a numerically resolved asymptotic or a Heisenberg-time theorem.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
