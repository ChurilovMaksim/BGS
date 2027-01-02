#!/usr/bin/env python3
"""Independent finite flat thin-aperture and exact singleton-Bass diagnostics.
Not a nonlinear native W6 check or a proof of an asymptotic limit."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from itertools import product
from math import sin,pi,log
import json
def connector(D,M,p):
 x=(np.arange(M)+.5)/M-.5
 return np.sqrt(D*p)/M*np.exp(-2j*pi*D*x[:,None]*x[None,:])
def info(F):
 M=F.shape[0];rr=abs(F[0,0])**2
 C=F.conj().T@F;l=np.linalg.eigvalsh(C)
 a=2*(M-1)*rr-l;b=((M-1)*rr)**2
 z1=(M*M-2*M)*rr-float(np.sum(a))
 z2=(M*M-2*M)*rr**2-2*float(np.sum(b-a*a/2))
 z3=(M*M-2*M)*rr**3-3*float(np.sum(-a*b+a**3/3))
 return l,(z1,z2,z3)
def walk(F,k):
 m=len(F);t=0j
 groups=[a for a in product(range(m),repeat=k)if all(a[i]!=a[(i+1)%k]for i in range(k))]
 for a in groups:
  for b in groups:
   u=1+0j
   for i in range(k):
    u*=F[a[i],b[i]]*F[a[(i+1)%k],b[i]].conjugate()
   t+=u
 return t
counts={'direct_proper_cycles':0,'gram_moments':0,'true_finite_log_germ':0,'thin_periodic_integral':0,'adverse_ordinary_log':0};rows=[]
for D,M,p in [(1.2,3,.0625),(2.3,4,.0625),(1.6,4,.81),(2,5,1.0)]:
 F=connector(D,M,p);l,z=info(F)
 assert abs(z[0])<1e-12
 for k in (2,3):
  v=walk(F,k);assert abs(v-z[k-1])<2e-11
  counts['direct_proper_cycles']+=1
# Exact scalar Bass factors of the quadrature matrix. Do not equate its
# finite raw determinant to the full infinite chart; report the discrepancy.
for D,M in [(4,64),(8,128),(16,384),(32,768),(64,1536)]:
 p=1/16;F=connector(D,M,p);l,z=info(F);rr=abs(F[0,0])**2
 assert abs(float(l.sum())-D*p)<2e-10
 assert min(l)>-1e-10 and max(l)<p+1e-8
 assert z[1]>0 and z[2]>0
 counts['gram_moments']+=3
 errs=[]
 for t in (0.25,1.0,1.75,2.1,3.0,-0.5,-1.25):
  a=2*(M-1)*rr-l;b=((M-1)*rr)**2
  val=(2*M-M*M)*np.log1p(-rr*t)-float(np.sum(np.log1p(a*t+b*t*t)))
  target=-p*t-log(1-p*t)
  assert abs(val/D-target)<max(0.7*abs(target),0.00005)
  # Incorrect ordinary one-Gram log drops the required linear +edge
  # normalization and cannot match at small positive t.
  if t==.25:
   wrong=-float(np.sum(np.log1p(-l*t)))/D
   assert abs(wrong-target)>10*max(abs(val/D-target),1e-9)
   counts['adverse_ordinary_log']+=1
  errs.append(abs(val/D-target))
  counts['true_finite_log_germ']+=1
 rows.append(dict(D=D,M=M,gram2_ratio=float(np.sum(l*l)/(D*p*p)),gram3_ratio=float(np.sum(l**3)/(D*p**3)),op=float(max(l)),Z2_overD=z[1]/D,Z3_overD=z[2]/D,max_log_error=max(errs)))
assert rows[-1]['gram2_ratio']>rows[0]['gram2_ratio']
assert rows[-1]['max_log_error']<rows[0]['max_log_error']
# Exact midpoint geometric factor for periodic fine indicator: ratio
# of sinc terms gives its normalized integral even at high frequency.
for D,M,alpha in product((4,16,64,256),(64,512,4096),(.2,.25,.5)):
 for b in (-2*D,-D,-.1,0.,.1,D,2*D):
  x=(np.arange(M)+.5)/M-.5
  half=b/(2*M)
  # scipy/numpy sinc normalized pi; per cell exact integration.
  actual=alpha/M*np.sinc(alpha*half/pi)*np.sum(np.exp(1j*b*x))
  full=np.sinc(b/(2*pi))
  assert abs(actual-alpha*full)<= min(2.,2*abs(b)/M)+2e-12
  if abs(half)<.3:
   # Exact stronger quadratic periodic discrepancy away from aliasing.
   assert abs(actual-alpha*full)<=2*(b/M)**2+2e-12
  counts['thin_periodic_integral']+=1
print(json.dumps(dict(counts=counts,finite_rows=rows,scope='independent finite scalar flat thin-aperture quadrature, exact discrete Bass identity, no literal asymptotic or W6 claim',status='PASS'),sort_keys=True))
