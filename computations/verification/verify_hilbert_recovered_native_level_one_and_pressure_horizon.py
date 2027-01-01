#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,math
from itertools import product
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from scipy.linalg import expm
mp.mp.dps=120
tau=mp.mpf('1e-80');P=mp.pi;rt2=mp.sqrt(2);rest=lambda z:mp.sin(z)-z*mp.cos(z)
r={0:1,1:.5,-1:.5,7:-.5,-7:-.5,6:-.25,-6:-.25,8:-.25,-8:-.25}
v=sum(mp.mpf(coef)*rest(P*j*j/rt2) for coef,j in [('.1',1),('-.05',6),('.9',7),('-.05',8)])-mp.mpf('.006')*sum(z*rest(P*(j*j-mp.mpf('.5'))/rt2) for j,z in r.items())
assert mp.mpf('39.83472672416914698852')<v<mp.mpf('39.83472672416914698865')
assert (v-38)*tau>mp.mpf('3e-90') and 2*mp.log1p(38*tau)>mp.mpf('7.59e-79')
# Direct native N=3, unnormalized trace powers of the literal matrix at 120 digits,
# then actual heat in the raw cut/join representation checked against actual hook characters.
def actual(N):
 z=[mp.exp(2j*P*l/N) for l in range(N)];M=mp.matrix(N);A=mp.zeros(N)
 for x in range(N):
  cs=lambda j,y:mp.cos(2*P*j*y/N);sn=lambda j,y:mp.sin(2*P*j*y/N);rho=lambda y:(1-cs(7,y))*(1+cs(1,y))
  A[x,x]=cs(7,x)+rho(x)/10+rho(x)*sn(1,x)/100-mp.mpf('.1')
  h=mp.mpc(-3,-4)/5*rho((x+pow(2,-1,N))%N)/200
  A[x,(x+1)%N]=h;A[(x+1)%N,x]=mp.conj(h)
  for y in range(N):M[x,y]=z[(-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
 return mp.expm(mp.j*N*tau*A)*M,M
def parts(n,lo=1):
 if n==0:yield ();return
 for a in range(lo,n+1):
  for b in parts(n-a,a):yield (a,)+b
def rawgen(k,N):
 ps=list(parts(k));ix={p:i for i,p in enumerate(ps)};G=mp.zeros(len(ps))
 for u,p in enumerate(ps):
  G[u,u]=-mp.mpf(k)/2
  for i,a in enumerate(p):
   rr=list(p);rr.pop(i)
   for b in range(1,a):G[u,ix[tuple(sorted(rr+[b,a-b]))]]-=mp.mpf(a)/(2*N)
   for j in range(i+1,len(p)):
    kk=list(p);c=kk.pop(j);kk.pop(i);G[u,ix[tuple(sorted(kk+[a+c]))]]-=mp.mpf(a*c)/N
 return ps,G,ix[(k,)]
true=hcaps=degree=0;worst=mp.mpf(0)
for N in [3,5,7]:
 U,M=actual(N);F0=mp.eye(N);p=[N]
 for j in range(1,min(6,N)+1):
  F0=F0*U;p.append(sum(F0[i,i] for i in range(N)))
 assert mp.norm(U.H*U-mp.eye(N))<mp.mpf('1e-116') and mp.norm(U-M)>mp.mpf('1e-81')
 h=[mp.mpf(1)];e=[mp.mpf(1)]
 for k in range(1,min(6,N)+1):
  h.append(sum(p[j]*h[k-j] for j in range(1,k+1))/k);e.append(sum((-1)**(j-1)*p[j]*e[k-j] for j in range(1,k+1))/k)
  char=[sum((-1)**v*h[k-l+v]*e[l-v] for v in range(l+1)) for l in range(k)]
  ps,G,at=rawgen(k,N);vals=mp.matrix([mp.fprod(p[j] for j in s) for s in ps])
  for age in [2*mp.log1p(38*tau),mp.mpf('.017'),mp.mpf('.31')]:
   ans=sum((-1)**l*mp.exp(-age*(mp.mpf(k)+mp.mpf(k*(k-1-2*l))/N)/2)*char[l] for l in range(k))
   err=abs(ans-(mp.expm(age*G)*vals)[at]);assert err<mp.mpf('1e-114');worst=max(worst,err);true+=1
# Exact arbitrary phase-free logarithmic series and coefficient-majorization even at growing orders.
for m in [1,2,3,7]:
 for a in [F(3,2),F(2),F(11,5)]:
  for sign in [1,-1]:
   p=[F(0)]+[a**k*(m if k%4 else -m) for k in range(1,48)]
   h=[F(1)]
   for k in range(1,len(p)):
    h.append(sum((sign**(i-1))*p[i]*h[k-i] for i in range(1,k+1))/k)
    assert abs(h[k])<=math.comb(k+m-1,m-1)*a**k;hcaps+=1
# Distinct synthetic examples at the same root radius and a true finite Haar-free derivative.
for a in [1.32,1.63,2.1]:
 for k in range(7,40,2):
  n=math.floor(a**k/k);N=(n//k if (n//k)%2 else n//k-1)*k
  if N<k:continue
  # At threshold E ≤ N² a^-2k/k divided by geometric residual, not an actual U_N claim from this model.
  en=-(N*N/k)*np.log1p(-a**(-2*k));assert en<=1.01/k**3;degree+=1
print(json.dumps(dict(literal_level_one_log_derivative=mp.nstr(v,47),literal_positive_time_strict_lower=mp.nstr(2*mp.log1p(38*tau),18),
genuine_U3_U5_U7_true_hooks_vs_independent_raw_partition_generator=true,max_absolute_120_digit_error=mp.nstr(worst,5),
exact_general_majorant_coefficients=hcaps,distinct_radius_nonsingular_endpoint_combs=degree),sort_keys=True,indent=2))
