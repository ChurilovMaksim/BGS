#!/usr/bin/env python3
"""Finite independent determinantal processes, frequency inversion and exact variance controls.
These verify the finite identities, not the infinite sine or native convergence theorem.
"""
import itertools,math,json,random
from fractions import Fraction as R
from sympy import QQ_I as G
import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad

def need(ok,msg):
 if not ok: raise ArithmeticError(msg)

def det(mat):
 if not mat:return 1
 ans=1;a=[r[:] for r in mat];n=len(a)
 for i in range(n):
  p=next((k for k in range(i,n) if a[k][i]),None)
  if p is None:return 0
  if p!=i:a[p],a[i]=a[i],a[p];ans=-ans
  v=a[i][i];ans*=v
  for k in range(i+1,n):
   t=a[k][i]/v
   for j in range(i+1,n):a[k][j]-=t*a[i][j]
 return ans

def cases():
 rr=random.Random(2741271);detct=varct=terms=0;freq=inv=0;worst=0.
 for n in (3,4,5,6,8):
  for rank in sorted({1,n//2,n-1}):
   z=[R(rr.choice([1,2,3,5,7])) for i in range(n)];norm=sum(v*v for v in z)
   H=[[R(i==j)-2*z[i]*z[j]/norm for j in range(n)] for i in range(n)]
   K=[[sum(H[i][k]*H[j][k] for k in range(rank)) for j in range(n)] for i in range(n)]
   subs=list(itertools.combinations(range(n),rank))
   probs=[det([[K[i][j] for j in S] for i in S]) for S in subs];need(min(probs)>=0 and sum(probs)==1,'projection process exact normalization');terms+=len(subs)
   f=[R(3*i+2, i+7) for i in range(n)];lv=[sum(f[j] for j in S) for S in subs];mean=sum(p*w for p,w in zip(probs,lv));var=sum(p*(w-mean)**2 for p,w in zip(probs,lv))
   var2=sum((f[i]-f[j])**2*K[i][j]**2 for i in range(n) for j in range(n))/2;need(var==var2,'independent exact finite projection variance identity');varct+=1
   for jj in range(3):
    p=[R(rr.randint(-20,20),9) for i in range(n)];E=[G((1-u*u)/(1+u*u),2*u/(1+u*u)) for u in p]
    expected=sum((G(v)*math.prod(E[j] for j in S) for v,S in zip(probs,subs)),G.zero)
    exact=det([[G.one*(i==j)+(E[i]-1)*G(K[i][j]) for j in range(n)] for i in range(n)])
    need(expected==exact,'rational DPP multiplicative functional vs enumerated support');detct+=1
   if n<=6 and rank==n//2:
    # Finite C_R over a discrete sine-like Fourier/point statistic. Compare the
    # proposed q=2 integrand to an independently enumerated probability for each site set.
    loc=np.linspace(-2.87,2.52,n);wR=2.1;ts=np.array([.032,.764]);coef=np.array([1/(np.pi*(t-loc)) for t in ts]);pr=np.array([float(v) for v in probs]);atoms=np.array([np.sum(coef[:,S],axis=1) for S in subs]);Kf=np.array(K,dtype=float)
    true=float(np.dot(pr,np.prod(ndtr(wR*(1-atoms))-ndtr(wR*(-1-atoms)),axis=1)))
    u,w=np.polynomial.legendre.leggauss(128);u=u*9*wR;w=w*9*wR;zz=2*np.sinc(u/np.pi)*np.exp(-u*u/(2*wR*wR))*w/(2*np.pi)
    phase=np.exp(1j*u[:,None,None]*coef[0][None,None,:]+1j*u[None,:,None]*coef[1][None,None,:]);D=np.linalg.det(np.eye(n)+(phase-1)[...,None]*Kf);J=float(np.sum(D*(zz[:,None]*zz[None,:])).real)
    worst=max(worst,abs(J-true));need(abs(J-true)<6e-10,'Fourier-smoothed two-bit via actual finite DPP determinant vs direct conditional Gaussian probabilities');freq+=1
 return detct,varct,terms,freq,worst

def norms():
 checks=0;ratios=[]
 for R in (2.,8.,17.,63.,191.):
  for frac in (0.,.1,.24,.49,-.41):
   t=R*frac
   def one(x):
    ax=abs(x);u=min(1.,max(0.,ax/R-1));s=(1 if x>0 else -1)/R if R<ax<2*R else 0.
    return u/(np.pi*(t-x)),(s/(t-x)+u/(t-x)**2)/np.pi
   I=[(-np.inf,-2*R),(-2*R,-R),(R,2*R),(2*R,np.inf)]
   a=sum(quad(lambda x:one(x)[0]**2,l,r,epsabs=2e-15)[0] for l,r in I)
   b=sum(quad(lambda x:one(x)[1]**2,l,r,epsabs=2e-15)[0] for l,r in I)
   mean=sum(quad(lambda x:2*t/(np.pi*(t*t-x*x))*min(1.,max(0.,x/R-1)),l,r,epsabs=2e-15)[0] for l,r in [(R,2*R),(2*R,np.inf)])
   need(a*R<8 and b*R**3<64 and abs(mean)<=3*abs(t)/R+1e-12,'smooth tail norms and signed mean controls');checks+=1
   ratios.append([a*R,b*R**3]);
 return checks,np.max(ratios,axis=0).tolist()

if __name__=='__main__':
 a,b,c,d,e=cases();n,m=norms();print(json.dumps(dict(exact_fredholm_characteristic_identities=a,exact_projection_tail_variance_identities=b,enumerated_point_configurations=c,two_offset_gaussian_smoothed_DPP_integrals=d,worst_smoothed_probability_error=e,smooth_tail_threshold_variance_controls=n,max_scaled_f_and_derivative_L2_squared=m,scope='finite controls, not infinite rate or native law'),sort_keys=True))
