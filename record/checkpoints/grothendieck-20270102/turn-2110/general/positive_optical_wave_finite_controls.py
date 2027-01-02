import numpy as np
from scipy.special import roots_legendre
import json
rng=np.random.default_rng(20270102)
x,w=roots_legendre(48);x=(x+1)/2;w=w/2
cases=0;pointwise=0;maxerr=0.
for n in (2,3):
 grids=np.meshgrid(*([x]*(n-1)),indexing='ij')
 wg=np.meshgrid(*([w]*(n-1)),indexing='ij')
 rest=np.ones_like(grids[0]);weights=np.ones_like(rest);plist=[]
 for j in range(n-1):
  u=grids[j];plist.append(rest*u);rest*=1-u
  weights*=wg[j]*(n-j-1)*(1-u)**(n-j-2)
 plist.append(rest);p=np.stack(plist,axis=-1).reshape(-1,n);weights=weights.ravel()
 # np array alias precaution: plist appends products, so no overwritten arrays.
 for rep in range(6):
  theta=rng.uniform(-np.pi,np.pi,n)
  if rep==0:theta[1]=theta[0]
  h=rng.uniform(.7,1.3);H=h+rng.uniform(.4,1.4)
  s=np.exp(-h/n);r=np.exp(-H/n)
  z=np.exp(1j*(theta[None,:]+np.linspace(0,2*np.pi,2048,endpoint=False)[:,None]))
  D_s=abs(1-s*z)**2;D_r=abs(1-r*z)**2
  hs=(1-s*s)/D_s;hr=(1-r*r)/D_r
  Hs=((1+s*z)/(1-s*z)).sum(1);Hr=((1+r*z)/(1-r*z)).sum(1)
  gamma=(s-r)**2/((1-r*r)*(1-s*s))
  a=1/(D_s*D_r)
  pair=a.sum(1)**2-abs((a*z).sum(1))**2
  lhs=4*(s-r)**2*(1-s*r)**2*pair
  rhs=4*gamma*Hs.real*Hr.real-abs(Hs-Hr)**2
  e=np.max(abs(lhs-rhs));maxerr=max(maxerr,e);assert e<1e-10
  pointwise+=len(z)
  Qs=hs.mean(1);Qr=hr.mean(1)
  F=(r/s)**n*np.prod(D_s/D_r,axis=1)
  dhs=(2*s/n)*(s*D_s+(1-s*s)*(s-z.real))/D_s**2
  dhr=(2*r/n)*(r*D_r+(1-r*r)*(r-z.real))/D_r**2
  Lh=np.mean(F*Qs);LH=-np.mean(F*Qr)
  Lhh=np.mean(F*(Qs**2+dhs.mean(1)));LHH=np.mean(F*(Qr**2-dhr.mean(1)))
  delta=r*z/(1-r*z)-s*z/(1-s*z)
  dd=-r*z/(n*(1-r*z)**2)
  Hv=hr@p.T;dv=delta@p.T
  HvH=dhr@p.T;dvH=dd@p.T
  P=abs(dv)**2/Hv
  PH=2*np.real(dvH*np.conj(dv))/Hv-abs(dv)**2*HvH/Hv**2
  ep=P@weights;eph=PH@weights
  j=np.mean(F*(2*ep+Qs-Qr))
  jH=np.mean(F*(-Qr*(2*ep+Qs-Qr)+2*eph-dhr.mean(1)))
  a0=h/n;b0=H/n
  k=(np.cosh(a0)*np.cosh(b0)-1)/(np.sinh(a0)*np.sinh(b0))
  kH=(np.cosh(b0)-np.cosh(a0))/(n*np.sinh(a0)*np.sinh(b0)**2)
  cH=(2*np.sinh(b0)/(np.cosh(b0)-np.cosh(a0))-1/np.tanh(b0))/n
  wave=LHH-Lhh+2*(kH-k*cH)*Lh-2*cH*LH
  defect=2*(jH-cH*j)
  e=abs(wave-defect);maxerr=max(maxerr,e);assert e<2e-10,(n,rep,wave,defect)
  cases+=1
print(json.dumps(dict(pointwise_pair_kernel_checks=pointwise,finite_wave_residual_cases=cases,max_abs_error=float(maxerr)),sort_keys=True))
