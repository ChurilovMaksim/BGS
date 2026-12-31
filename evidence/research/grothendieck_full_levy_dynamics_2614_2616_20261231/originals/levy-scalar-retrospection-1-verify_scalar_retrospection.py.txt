import json, math
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.chebyshev import chebval2d,chebvander
rng=np.random.default_rng(3112)
checks={};errs={}
def ck(k,x,tol=1e-8):
 checks[k]=checks.get(k,0)+1;errs[k]=max(errs.get(k,0),float(abs(x)));assert abs(x)<tol,(k,x)
def le(k,x,tol=1e-8):
 checks[k]=checks.get(k,0)+1;errs[k]=max(errs.get(k,0),float(max(0,x)));assert x<tol,(k,x)
def fields(n,a,b,lam,theta):
 z=lam[None,:]*np.exp(1j*np.asarray(theta))[:,None];A=np.exp(-(b+a)/n);C=np.exp(-(b-a)/n)
 f=np.exp(-2*a)*np.prod((1-C*z)*(1-C/z)/((1-A*z)*(1-A/z)),axis=1)
 haar=np.exp(-2*a)*(1+(A-C)**2*sum(C**(2*j) for j in range(n))/(1-A*A))
 recip=(1/np.sinh(a/n)**2-1/np.sinh(b/n)**2)/(4*n*n)
 return f,haar,recip

def W(n,a,b,lam,grid):
 f,ha,r=fields(n,a,b,lam,grid);return (np.mean(f)-ha)*r
for n in (3,7,11):
 for lam in (np.ones(n,dtype=complex),np.exp(2j*np.pi*rng.random(n))):
  theta=2*np.pi*np.arange(8192)/8192
  for a,b in ((.3,.7),(.7,.3),(.5,.5),(.3,.31)):
   for im in (0.,.4,8.,1000.):
    for ax,bx in ((a+1j*im,b),(a,b+1j*im)):
     # Swap analytic continuation for reversed real margins, including diagonal.
     w=W(n,ax,bx,lam,theta);ws=W(n,bx,ax,lam,theta);ck('antisymmetry_complex_real',abs(w+ws)/max(1,abs(w)),2e-8)
     if ax.real>bx.real:ax,bx=bx,ax
     f,ha,r=fields(n,ax,bx,lam,theta);le('one_complex_variable_ratio_bound',max(abs(f))-1)
     le('complex_reciprocal_bound',abs(r)-.25*(ax.real**-2+bx.real**-2))
  # Tensor Chebyshev reconstruction, not an asymptotic proof. Rectangle straddles diagonal.
  m=.6;r=m/4;ac=.6;bc=.61;degree=28;nodes=np.cos(np.pi*(np.arange(degree)+.5)/degree);V=chebvander(nodes,degree-1)
  smalltheta=2*np.pi*np.arange(2048)/2048
  vals=np.array([[W(n,ac+r*x,bc+r*y,lam,smalltheta) for y in nodes] for x in nodes]);c=np.linalg.solve(V,np.linalg.solve(V,vals).T).T
  for x,y in ((.1+.2j,-.1+.3j),(.15j,.25j),(.4,-.3j)):
   truth=W(n,ac+r*x,bc+r*y,lam,smalltheta);pred=chebval2d(x,y,c);ck('joint_local_chebyshev',abs(pred-truth),1e-9)
# beta and exact harmonic rate at finite N
for k in range(1,15):
 for m in (.2,1.3,4.):
  # transformed [0,1] integrand avoids tails
  val=quad(lambda v:v**(k-1)*(1-v)**(k+1),0,1,epsabs=1e-14)[0]*m**(-k-2)
  exact=m**(-k-2)*math.factorial(k-1)*math.factorial(k+1)/math.factorial(2*k+1)
  ck('beta_integral',abs(val/exact-1),2e-9)
  le('factorial_power_bound',math.factorial(k)*math.factorial(k+1)/math.factorial(2*k+1)-1)
 for p,q in ((.3,1.1),(2.,3.),(1.,.1)):
  # algebra via exact integral moment
  val=(2*math.pi*p*q)**k/(p+q)**k
  exp=(2*math.pi*p*q/(p+q))**k
  ck('harmonic_rate_power',abs(val/exp-1),2e-12)
# Both imaginary variables: the pointwise |ratio|<=1 shortcut is false.
n=7;a=.4+1j*np.pi*n/2;b=.9-1j*np.pi*n/2
f,ha,r=fields(n,a,b,np.ones(n,dtype=complex),np.array([0.]));adverse=float(abs(f[0]));assert adverse>1e6
print(json.dumps({'checks':checks,'maximum_errors':errs,'adverse_both_complex_ratio_abs':adverse,'scope':'finite complex ratio, Chebyshev and beta/rate algebra checks only; analytic injectivity relies on the proof and scalar semigroup'},indent=2))
