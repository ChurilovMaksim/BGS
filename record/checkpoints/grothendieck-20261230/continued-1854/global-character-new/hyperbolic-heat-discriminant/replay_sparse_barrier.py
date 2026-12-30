import numpy as np
import math
checks=0
for N in [101,401,1601,4001]:
 for h in [.5,1.5]:
  K=max(2,int(N**.30)); r=math.exp(-h/N)
  idx=np.round(np.arange(K)*N/K).astype(int); roots=np.exp(2j*np.pi*idx/N)
  assert len(np.unique(idx))==K
  for d in range(1,min(K,4)):
   assert abs(np.sum(roots**d))<=np.pi*d*K/N+1e-10
  # exact original B and sparse replaced factors evaluated on a circle grid
  z=np.exp(2j*np.pi*(np.arange(2**17)+.314)/2**17)
  B0=(r**N-z**N)/(1-r**N*z**N)
  B1=B0.copy()
  new=np.exp(2j*np.pi*(np.arange(K)+.17)/(K+1))
  for old,nw in zip(roots,new):
   B1*=(r-nw*z)/(1-r*nw*z) * np.conj((r-old*z)/(1-r*old*z))
  coeff0=np.mean(B0*z**(-N)); coeff1=np.mean(B1*z**(-N));
  l1=np.mean(abs(B1-B0)); assert abs(coeff1-coeff0)<=l1+1e-10
  assert abs(abs(coeff0)-(1-r**(2*N)))<1e-8
  # verify simple uniform upper majorant from exact denominator: r>=1/2,
  # integral <= 2(1-r)*(π^-1)*(π/sqrt(2))*asinh(sqrt(2)/(1-r))
  bound=2*(1-r)/math.sqrt(2)*math.asinh(math.sqrt(2)/(1-r))
  assert l1<=2*K*bound+1e-8,(N,h,l1,2*K*bound)
  checks+=1
print('PASS',checks,'sparse replacement L1/central coefficient and grid powers')
