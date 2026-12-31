#!/usr/bin/env python3
if not __debug__: raise RuntimeError('Assertions required')
import math,json
from fractions import Fraction as F
import numpy as np

def pell(m):
 h,v=1,0
 for _ in range(m): h,v=h+2*v,h+v
 return h,v
h,v=pell(101);R=h//100;m=101;tau=F(1,10**80)
assert h==228725309250740208744750893347264645481
assert h*h-2*v*v==-1 and math.gcd(h,v)==1 and h%2==v%2==1
maxD=h+2*R;err=8*h*maxD*m*tau+2*h*10**4*m*tau
assert err<F(44,100)
# All Pell small cases verify exact parity and CRT reduction for complete labels.
num=0;directerr=0.;producterr=0.;adverse=0
for period in [1,3,5,7]:
 h0,v0=pell(period)
 assert h0*h0-2*v0*v0==-1 and math.gcd(h0,v0)==1
 if period<=5: ds=list(range(1,4*h0,2))
 else: ds=[1,3,5,7,9,h0-2,h0,h0+2,2*h0-1,2*h0+1,3*h0]
 a=np.arange(2*h0,dtype=np.int64);a1,a2=np.meshgrid(a,a,indexing='ij')
 b=np.arange(h0,dtype=np.int64)
 for D in ds:
  sign=(-1.)**((a1*(a1+a2))%2)
  phase=np.exp(2j*np.pi*((D*v0*(a1*a1-2*a2*a2))%(4*h0))/(4*h0))
  actual=(sign*phase).sum()/(2*h0)
  parity=sum((-1)**(e1*(e1+e2))*(1j**((D*v0*h0*(e1*e1-2*e2*e2))%4)) for e1 in [0,1] for e2 in [0,1])
  G1=np.exp(2j*np.pi*((D*v0*b*b)%h0)/h0).sum();G2=np.exp(2j*np.pi*((-2*D*v0*b*b)%h0)/h0).sum()
  product=parity*G1*G2/(2*h0)
  assert abs(parity)==2
  d=math.gcd(h0,D)
  directerr=max(directerr,abs(abs(actual)-d));producterr=max(producterr,abs(actual-product));assert abs(abs(actual)-d)<1e-10 and abs(actual-product)<1e-10
  assert abs(abs(G1)**2-h0*d)<1e-7 and abs(abs(G2)**2-h0*d)<1e-7
  if abs(abs(phase.sum()/(2*h0))-d)>1e-3:adverse+=1
  num+=1
# General Gauss gcd identity for composite odd moduli (including nonunits).
numg=0;gerr=0.
for mod in range(1,100,2):
 b=np.arange(mod,dtype=np.int64)
 for k in range(-mod,mod+1):
  g=np.exp(2j*np.pi*((k*b*b)%mod)/mod).sum();ref=mod*math.gcd(mod,k)
  gerr=max(gerr,abs(abs(g)**2-ref));assert abs(abs(g)**2-ref)<2e-8;numg+=1
assert adverse>5
print(json.dumps({'scope':'exact Pell/rational physical bound; finite complex Gauss/parity checks incl composite odd nonunits; no asymptotic numerical trace or native spectral inference','h101':str(h),'R':str(R),'rational_physical_error':str(err),'physical_error_float':float(err),'rank_threshold_floor':str((h-5)//(2*m)),'complete_gauss_cases':num,'max_direct_err':directerr,'max_crt_err':producterr,'arbitrary_odd_gauss_cases':numg,'max_gauss_square_err':gerr,'wrong_deck_omission_rejected':adverse},indent=2,sort_keys=True))
