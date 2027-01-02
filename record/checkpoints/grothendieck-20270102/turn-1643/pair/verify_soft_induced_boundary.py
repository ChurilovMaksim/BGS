import json, math
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linear_sum_assignment

def require(c):
 if not c:raise RuntimeError('check failed')

# Exact rational Cayley real-part bracket and complex occupation loss.
exact=0
for t in range(2,20):
 for x in (F(0),F(1,5),F(1,2),F(1)):
  for y in (F(0),F(1,2),F(2),F(7),F(100)):
   loss=2-2*t*(t+x)/((t+x)**2+y*y)
   f=loss-2*x/(t+x)
   require(f==2*t*y*y/((t+x)*((t+x)**2+y*y)))
   require(f>=0 and 2*x/(t+x)>=2*x/(t+1) and 2*x/(t+x)-2*x/(t+1)<=F(2,t*t))
   if x*x+y*y>=t*t:require(f>=F(1,5))
   exact+=4

rng=np.random.default_rng(4137)
def unitary(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d)).conj()

# Analytic boundary mean numerical control, nonnormal C and U.
maxerr=0.; cases=0
for n in (3,5,8):
 for trial in range(4):
  Q=unitary(n);C=Q@np.diag(rng.uniform(.05,.95,n))@Q.conj().T
  cs,Qc=np.linalg.eigh(C);Cs=Qc@np.diag(np.sqrt(cs))@Qc.conj().T
  U=unitary(n);th,V=np.linalg.eig(U);ph=np.angle(th)
  # np.linalg.eig unitary vectors are orthonormal up to tiny numerical error
  r=np.trace(C).real; I=np.eye(n)
  for t in (2.,8.,25.):
   fsum=0.;lsum=0.;cnt=0.
   for theta in 2*np.pi*(np.arange(4096)+.37)/4096:
    H=Cs@V@np.diag(1/np.tan((ph-theta)/2))@V.conj().T@Cs
    K=I-C+1j*H
    ev=np.linalg.eigvals(K);x=ev.real;y=ev.imag
    require(min(x)>-1e-8 and max(x)<1+1e-8)
    lsum+=np.sum(1-np.real((t-ev)/(t+ev)))
    fsum+=np.sum(2*t*y*y/((t+x)*((t+x)**2+y*y)))
    cnt+=np.count_nonzero(abs(ev)>=t)
   lsum/=4096;fsum/=4096;cnt/=4096
   maxerr=max(maxerr,abs(lsum-2*n/(t+1)))
   require(abs(lsum-2*n/(t+1))<2e-6 and fsum<=2*r/(t+1)+2e-6 and fsum>=2*r/(t+1)-2*n/t**2-2e-6)
   require(cnt<=10*r/(t+1)+1e-3);cases+=1
# Exact spectral damping matching test with separated coupled frequencies.
scaling=[]
for n in (20,40,80,160,320):
 U=np.diag(np.exp(2j*np.pi*np.arange(n)/n)); B=np.eye(n)*.7
 B[:n//2,n//2:]+=.2*np.eye(n//2);B[n//2:,:n//2]+=.2*np.eye(n//2)
 bs,V=np.linalg.eigh(B);T=V@np.diag(np.exp(-bs/n))@V.conj().T@U
 ev=np.linalg.eigvals(T);ref=np.exp(-.7/n)*np.diag(U)
 d=abs(ev[:,None]-ref[None,:])**2
 ii,jj=linear_sum_assignment(d); metric=n*d[ii,jj].sum(); scaling.append([n,float(metric)])
 require(metric<0.01)
print(json.dumps({'exact_scalar_checks':exact,'boundary_mean_cases':cases,'boundary_mean_max_error':maxerr,'microscopic_matching_scaled_errors':scaling,'scope':'finite algebra and nonnormal toy numerical controls; native asymptotic proofs separate'},sort_keys=True))
