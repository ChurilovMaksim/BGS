import sys, json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
from scipy.linalg import expm
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'inverse-global'/'signed-coproduct-recovered'))
from verify_native_signed_difference_level_coproduct import bare,symbol,symmat

def ir(r,q):
 if r==1:return 0.
 return -4*(1-q*q)**2*(r-1)*quad(lambda u:u*u*((q*q+u*u)/(1+u*u))**(r-2)/(1+u*u)**3,0,np.inf,epsabs=1e-12)[0]*2
# algebra both forms, including zero and sign
err=0
for r in (1,2,3,8,16,24,80):
 for q in (.2,.5,.9):
  x=quad(lambda u:2*(1-q*q)*((q*q+u*u)/(1+u*u))**(r-1)*(1-u*u)/(1+u*u)**2,-np.inf,np.inf,epsabs=1e-12)[0]
  err=max(err,abs(x-ir(r,q)));assert abs(x-ir(r,q))<1e-9
  if r>1:assert x<0
# Exact expectation by iid exponential marks / homogeneity. Haar simplex normalization cancels in degree-one functional.
def ward(angles,h,H,oversample=128,nquad=64):
 n=len(angles);ng=oversample*n;xs,ws=roots_legendre(nquad);s=(xs+1)/2;u=s/(1-s);w=ws/(2*(1-s)**2)
 acc=0.
 for st in range(0,ng,256):
  theta=angles[None,:]-2*np.pi*np.arange(st,min(ng,st+256))[:,None]/ng
  z=np.exp(1j*theta);A=np.exp(-H/n);C=np.exp(-h/n)
  p=((1+A*z)/(1-A*z)).real/n;d=2*(C-A)*z/((1-C*z)*(1-A*z))/n
  F=np.exp(-(H-h)+2*np.sum(np.log(abs(1-C*z))-np.log(abs(1-A*z)),axis=1));b=p.sum(1);v=0.
  for uj,wj in zip(u,w):
   t=uj/b;den=1+t[:,None]*p;prod=np.exp(-np.log(den).sum(1));d2=d/den
   v+=wj*prod*(abs(d2.sum(1))**2+(abs(d2)**2).sum(1))/b
  acc+=np.sum(F*(2*d.real.sum(1)+v))
 return np.pi*acc/ng
n=41;M=bare(n);A=symmat(n,symbol()).toarray();assert np.linalg.norm(M.conj().T@M-np.eye(n))<1e-10
out={};q=.5
for tau in (0.,1e-80,.002,.02):
 U=expm(1j*n*tau*A)@M;ang=np.angle(np.linalg.eigvals(U));out[str(tau)]={}
 for h in (.2,.1,.05):
  v=ward(ang,h,2*h,128,64);v2=ward(ang,h,2*h,256,96);out[str(tau)][str(h)]=[v,v2,abs(v-v2)]
# Exact label-Palm limit for N=41 bare (4 roots multiplicity 8, one mult 9) and limiting tower law.
lim41=(32*ir(8,q)+9*ir(9,q))/(2*41)
limtower=sum((40/41)*41.**(-k)*8*(k+1)/(41/5)*ir(8*(k+1),q)/2 for k in range(20))
rigid={str(h):ward(2*np.pi*np.arange(n)/n,h,2*h,256,96) for h in (.2,.1,.05)}
print(json.dumps(dict(rigid_lattice=rigid,algebra_maxerr=err,finite_ward=out,small_height_bare_N41=lim41,small_height_bare_tower=limtower,scope='finite quadrature at actual symbol; tau=1e-80 numerically indistinguishable from bare, .002/.02 calibrated adverse only; not asymptotic evidence'),indent=2))
