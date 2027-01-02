"""Adverse stability of exact winding inversion and observed native-port estimates, not a local limit proof."""
import numpy as np, json, math
from fractions import Fraction as F
from collections import Counter
from math import comb,factorial,pi
from scipy.optimize import brentq
from scipy.integrate import quad
rng=np.random.default_rng(55171);C=Counter();E={}
def require(k,p):
 if not p:raise ValueError((k,p))
 C[k]+=1
def err(k,x,t):
 E[k]=max(E.get(k,0.),float(abs(x)));require(k,abs(x)<t)
def roots(a,p):
 n=len(a)+1;phase=lambda t:n*t+2*np.angle(1-a*np.exp(-1j*t)).sum()
 arg=np.angle(-p);lo=-.41; starts=math.ceil((phase(lo)-arg)/(2*pi))
 vals=[brentq(lambda t:phase(t)-arg-2*pi*l,lo,lo+2*pi,xtol=1e-14) for l in range(starts,starts+n)]
 return np.array(sorted(np.mod(vals,2*pi)))
def match(theta,tau):
 a=np.sort(np.mod(theta,2*pi));b=np.sort(np.mod(tau,2*pi))
 return min(max(abs(np.angle(np.exp(1j*(a-np.roll(b,j)))))) for j in range(len(a)))
for k in [1,2,4,8,32,128,1000]:
 for eta in [2e-5,2e-7,2e-9,2e-11,2e-13]:
  h=eta/k;u=h/(2-h);f=lambda t:np.tan(t/(2*k))*np.tan(t/2)-u
  t=brentq(f,0,.1,xtol=1e-22,rtol=1e-14)
  err('sharp_known_phase_scalar_splitting_relative',t/np.sqrt(2*k*h)-1,2e-5)
  require('fixed_phase_sqrt_modulus_is_needed',t>np.sqrt(k*h))
for n in [2,3,5,8,12,16]:
 for mode in ('simple','two_sites','near_scalar','cluster'):
  for rep in range(6):
   q=2 if mode=='two_sites' else n;ang=rng.uniform(-2.6,2.6,q)
   if mode in ('near_scalar','cluster'):ang[:n if mode=='near_scalar' else max(2,n//2)]*=0.00001
   ev=np.exp(1j*ang[np.arange(n)%q]);det=ev.prod();N=n;h=2e-11;nrow=[]
   for r in range(2):
    Q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    U=Q.conj().T@(ev[:,None]*Q);A=U[1:,1:]
    z=np.linalg.eigvals(A);z=z+h*np.exp(1j*rng.uniform(-pi,pi,n-1));z=z*np.minimum(1,(1-h)/np.maximum(abs(z),1e-99));nrow.append(z)
   z,w=nrow;R=w.sum()-z.sum();B=z.prod()-w.prod()
   if abs(R)>10*n*h:
    P=B/np.conj(R);P/=abs(P);md=match(np.angle(ev),roots(z,(-1)**n*P));bound=2*np.sqrt(2*n*h)+10*n*h/abs(R)
    err('empirical_contrast_angular_error_ratio',abs(np.angle(P/det))/(n*h/abs(R)),9)
    require('actual_noisy_openings_root_certificate',md<5*bound)
   # Explicit deterministic N^2 two-ray dictionary; retain *actual* coordinate basis U produced above.
   nu=np.trace(U)/n;sig=np.sqrt(max(0,1-abs(nu)**2));d=np.diag(U);contrast=np.max(abs(d[:,None]-d))
   for j in range(n):
    for k in range(j+1,n):
     m=(d[j]+d[k])/2
     for c in (1,1j):
      z=.5*(c*U[j,k]+np.conj(c)*U[k,j]);contrast=max(contrast,abs((m+z)-(m-z)))
   require('polarization_dictionary',contrast+1e-11>=sig/np.sqrt(n))
# Collinear two-point spectrum: mass of +1 Beta(k,N-k). Verify inclusive elementary small-ball bound via its exact L2 density peak.
for n in [2,3,4,6,9,16,30,50]:
 for k in range(1,n):
  l=n-k
  norm=F(factorial(n-1),factorial(k-1)*factorial(l-1))
  convpeak=(norm**2)*F(factorial(2*k-2)*factorial(2*l-2),factorial(2*n-3))
  v=F(2*k*l,n*n*(n+1))
  require('line_supported_beta_density_standardized_peak',convpeak**2*v<=1)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'maximum_errors':E,'scope':'finite adverse phase-known sharpness, matrix and probability tests only'},sort_keys=True,indent=2))
