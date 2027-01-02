"""Finite Schur decomposition, slanted porosity and sharp singular-pivot controls."""
import itertools,math,json,sys
from fractions import Fraction
import numpy as np
rng=np.random.default_rng(20270102); counts={};maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
for d in range(2,11):
 for rep in range(80):
  B=rng.normal(size=(d-1,d-1))+4*np.eye(d-1)
  b=rng.normal(size=d-1);c=rng.normal(size=d-1);s=rng.uniform(.25,3)*(-1 if rep%2 else 1)
  a=s+b@np.linalg.solve(B,c)
  A=np.block([[np.array([[a]]),b[None,:]],[c[:,None],B]])
  sx=np.linalg.solve(B.T,b);sy=np.linalg.solve(B,c)
  check("actual_slow_block_det",np.linalg.det(A)/np.linalg.det(B)-s,2e-9)
  for _ in range(5):
   x=rng.normal(size=d);y=rng.normal(size=d)
   true=x@A@y;shear=s*x[0]*y[0]+(x[1:]+sx*x[0])@B@(y[1:]+sy*y[0])
   check("bilinear_schur_shears",true-shear,5e-11)
  S=np.eye(d);S[1:,0]=sx;T=np.eye(d);T[1:,0]=sy
  check("volume_preserving_left",np.linalg.det(S)-1,1e-12)
  check("volume_preserving_right",np.linalg.det(T)-1,1e-12)
# Genuine relative slanted-center box inclusion, at a uniform scale-dependent hole.
for d in [2,3,5,8]:
 for alpha in [.12,.4,.7,.9]:
  for slopeBound in [.2,1.3,7]:
   nu=.2
   eta=min(.2,(nu/(16*max(1,slopeBound)))**(1/(1-alpha)))
   for l in [1,.1,.001,1e-6]:
    u=eta*l; S=rng.uniform(-slopeBound,slopeBound,d-1)
    for pos in [-.5,-.05,.44]:
     # hole center before shear (x*, old slow=0); target center slow=0 after shear.
     shift=S*pos*u
     width=nu*u/8; slow=nu*u**alpha/8
     for signs in itertools.product([-1,1],repeat=min(d,5)):
      actual=np.resize(np.array(signs),d); x=width*actual[0];y=slow*actual[1:]-shift-S*x
      check("slanted_hole_fast_inclusion",max(0,abs(x)-nu*u/2),1e-30)
      check("slanted_hole_slow_inclusion",max(0,np.max(abs(y))-nu*u**alpha/2),1e-25)
# Exact parameter feasibility for many dimensions and near-critical porosity.
for d in [2,3,4,8,16,32,64]:
 for alpha in [Fraction(1,10),Fraction(3,5),Fraction(99,100)]:
  for sigma in [Fraction(51,100),Fraction(3,4),Fraction(1)]:
   bottom=Fraction(d+2,2*(d+3))
   eps=min((sigma-Fraction(1,2))/4,(1-alpha)/(8*(1+alpha)),(Fraction(1,2)-bottom)/4)
   A=Fraction(1,2)+eps; B=alpha*A; theta=(max(B,bottom)+1-A)/2
   q=(Fraction(1,2)+min(Fraction(1),(A-theta)/(1-2*theta)))/2
   for v in [A-Fraction(1,2),sigma-A,theta-B,theta-bottom,1-A-theta,Fraction(1,2)-theta,q-Fraction(1,2),(A-theta)/(1-2*theta)-q,(d+3)*theta-Fraction(d,2)-1,(d+1)*theta-Fraction(d,2)]:
    if v<=0:raise RuntimeError("exponent guard failed")
    counts["exact_exponent_guards"]=counts.get("exact_exponent_guards",0)+1
# Exact third-order mixed phase error on an actual genuinely coupled multivariate polynomial.
for d in [2,3,5,8]:
 A=rng.normal(size=(d,d)); T=rng.normal(size=(d,d,d));R=rng.normal(size=(d,d,d))
 def phase(x,y):return x@A@y+np.einsum('ijk,i,j,k',T,x,x,y)+np.einsum('ijk,i,j,k',R,x,y,y)
 for rep in range(60):
  x0=rng.normal(size=d);y0=rng.normal(size=d)
  a=A+np.einsum('ijk,j->ik',T,x0)+np.einsum('jik,j->ik',T,x0)+np.einsum('ijk,k->ij',R,y0)+np.einsum('ikj,k->ij',R,y0)
  for eps in [.1,.01,.002]:
   dx=eps*rng.uniform(-1,1,d);dy=eps*rng.uniform(-1,1,d)
   mixed=phase(x0+dx,y0+dy)-phase(x0+dx,y0)-phase(x0,y0+dy)+phase(x0,y0)
   bound=(np.sum(abs(T))+np.sum(abs(R)))*eps**3
   check("actual_cubic_mixed_remainder",max(0,abs(mixed-dx@a@dy)-bound),1e-10)
# Sharp singular pivot: exact cofactors and actual Gaussian Fourier covariance in mixed coordinates.
for d in range(2,9):
 for rep in range(12):
  # Swap fast with a null slow direction; perturb other slow directions by invertible blocks.
  A=np.eye(d);A[0,0]=A[1,1]=0;A[0,1]=A[1,0]=1
  L=np.eye(d);R=np.eye(d);L[1:,1:]=rng.normal(size=(d-1,d-1))+4*np.eye(d-1);R[1:,1:]=rng.normal(size=(d-1,d-1))+4*np.eye(d-1)
  A=L@A@R
  a=np.linalg.inv(A).T
  check("singular_slow_pivot_fast_zero",a[0,0],2e-11)
  if abs(np.linalg.det(A))<1e-6: raise RuntimeError("bad adverse matrix")
  for sigma in [.6,.8]:
   for h in [1e-6,1e-12,1e-20]:
    cov=a@np.diag([h**(2-2*sigma)]+[h*h]*(d-1))@a.T
    # Uniform rescaled fast variance tends to zero as h^(2-2sigma).
    expected=h*h*np.sum(a[0,1:]**2)
    check("sharp_adverse_fast_variance",cov[0,0]-expected,1e-24)
    if cov[0,0]<0 or np.trace(cov)<0:raise RuntimeError("negative Gaussian variance")
    counts["singular_pivot_gaussian_control"]=counts.get("singular_pivot_gaussian_control",0)+1
if "--bad" in sys.argv:check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
