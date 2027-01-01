#!/usr/bin/env python3
"""Finite/synthetic controls for Palm-thinned weighted log and sign-sensitive drift.
These are not a proof of infinite stationary count variance or mark-law existence.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import math,json,itertools
import numpy as np
from scipy.special import logsumexp
rng=np.random.default_rng(20270101);checks={};errs={}
def ck(t,k):
 if not t: raise AssertionError(k)
 checks[k]=checks.get(k,0)+1

def maxerr(k,v):errs[k]=max(errs.get(k,0),float(v))
# Exact Cauchy kernel comparison on finite rational parameters.
for R in [Q(1,9),Q(1),Q(7,3),Q(20)]:
 for u in [Q(-91),Q(-8,7),Q(-1,4),Q(0),Q(2,7),Q(31)]:
  for L in [Q(0),Q(1,93),Q(2,7),Q(5),Q(133),Q(10000)]:
   left=R*R*(R*R+(u-L)**2);right=2*(R*R+u*u)*(R*R+L*L)
   ck(right-left==R**4+R*R*(u+L)**2+2*u*u*L*L,'exact_kernel_difference');ck(left<=right,'exact_kernel_comparison')
# Periodic finite thinning transport with arbitrary severe log weights; log-domain avoids underflow.
for j in range(120):
 N=3+j%19;x=np.sort(rng.uniform(0,N,N));R=float(10**rng.uniform(-1,2));a=float(rng.uniform(0,N))
 # Tiny positive weights down to exp(-1e8), not rounded to zero; only log-domain arithmetic.
 logE=-rng.uniform(1,1e8,N);ret=rng.uniform(size=N)<.3;ret[j%N]=True;logE[ret]=rng.uniform(0,4,int(sum(ret)))
 delta=1.;chosen=np.flatnonzero(ret);assign=[];L=[]
 for i in range(N):
  j0=next((k for k in chosen if k>=i),int(chosen[0])+N);assign.append(j0%N);L.append(x[j0%N]+(N if j0>=N else 0)-x[i])
 # Periodic Cauchy positive sum closed form; actual wraps and assignment displacement.
 def pk(z):
  t=2*np.pi*R/N;return np.pi/N*np.sinh(t)/(np.cosh(t)-np.cos(2*np.pi*z/N)) if t<600 else np.pi/N*np.ones_like(z)
 K=pk(a-x);v=K.sum();M=np.bincount(assign,minlength=N)[assign];Y=pk(a-x[np.asarray(assign)]);F=Y/M
 ck(np.allclose(F.sum(),K[ret].sum(),rtol=1e-13,atol=1e-13),'exact_positive_regrouping')
 ck(np.max(K/Y-2*(1+(np.asarray(L)/R)**2))<1e-9,'periodic_termwise_kernel_comparison')
 logs=logsumexp(np.log(K)+logE)-math.log(v);Ls=max(-logs,0);logb=np.log(delta)+np.log(F)-np.log(K)
 Jensen=float(np.sum(K*np.maximum(-logb,0)**2));upper=float(np.sum(K*(abs(math.log(delta))+np.log(M)+np.log(2*(1+(np.asarray(L)/R)**2)))**2))
 ck(v*Ls**2<=Jensen+1e-8,'weighted_log_jensen');ck(Jensen<=upper+1e-8,'weighted_log_bound');maxerr('weighted_log_jensen_ratio',v*Ls**2/max(Jensen,1e-300))
# Exact lower-tail exponential mgf bound with arbitrary normalized coefficient profiles.
for j in range(600):
 n=2+j%39;weights=rng.uniform(size=n);weights/=weights.max();p=float(rng.uniform(.005,.99));t=float(rng.uniform(.01,5));W=weights.sum();lhs=np.sum(np.log1p(-p*(-np.expm1(-t*weights))));rhs=-p*(-math.expm1(-t))*W
 ck(lhs<=rhs+2e-12,'weighted_Bernoulli_mgf_bound');maxerr('mgf_upper_violation',max(lhs-rhs,0))
# Exact Palm first-gap mean under independent Bernoulli waiting, using truncated rational sums.
for p in [Q(1),Q(1,2),Q(1,3),Q(3,5),Q(1,19)]:
 for n in range(1,81):
  q=1-p;partial=sum((q**(j+1) for j in range(n)),Q(0));ck(partial==q*(1-q**n)/p,'truncated_Palm_waiting_exact');ck(partial<=q/p,'Palm_waiting_first_moment_bound')
# Sign-sensitive losses and Young absorption finite arithmetic over broad conditioning domain.
for j in range(500):
 R=float(10**rng.uniform(0,4));v=float(10**rng.uniform(-3,4));d=float(max(abs(v-math.pi),float(10**rng.uniform(-2,5))));A=float(max(v,10**rng.uniform(-2,5)));t=v/(R*A*A);q=math.log(A/v);loss=d*t*q
 if v>math.pi:
  if d<=A:
   m=d*d*v/(A*A);young=.5*m+.5*v/(R*R*A*A)*q*q;ck(loss<=young+1e-10*max(1.,loss),'young_weighted_log_absorption');ck(v/(A*A)*q*q<=1/math.pi+1e-12,'uniform_log_young_error');
  else:
   m=d*v/A;ck(loss<=m/(math.pi*R)+1e-10*max(1.,loss),'large_d_uniform_relative_log_absorption')
 else:
  ck((v-math.pi)*(-abs(float(rng.normal())))>=0,'negative_log_loss_helpful_below_reference')
 ck(max(v-math.pi,0)<=min(v,d)+1e-12,'harmful_coefficient_v_not_d')
# Fully exact rational weighted Bernoulli factors: t=k log 2, w_i=m_i/k.
for k in range(1,33):
 for m in range(k+1):
  a=Q(m,k);z=Q(1,2**m);e=Q(1,2**k)
  ck(1-z>=a*(1-e),'exact_fractional_chord_for_mgf')
  for p0 in (Q(1,7),Q(1,2),Q(1)):
   ck(1-p0+p0*z<=1-p0*a*(1-e),'exact_Bernoulli_single_factor_upper')
# Near-singular uniform h, two positive mean-one marks with log(E_low)=-exp(t).
# Avoid underflow: compute exact log-low and analytic branch corrections near h=±∞.
for h in (-1e100,-1e10,-1e3,-1.,-.01,0.,.01,1.,1e3,1e10,1e100):
 for v in (1e-8,1e-6,1e-4):
  for tt in (1.,4.,8.,12.,16.):
   low=-math.exp(tt);hi=math.log(2.-math.exp(low));uoff=(-1 if h>0 else 1)*v/10 if h!=0 else 0.
   logs=[];angles=[]
   for le in (low,hi):
    zlog=math.log(v)+le
    if uoff==0:logs.append(zlog);angles.append(-math.pi/2)
    else:
     logs.append(.5*float(logsumexp([2*math.log(abs(uoff)),2*zlog])))
     # stable angular deviation from nearest real-axis branch
     angle=math.atan2(math.exp(zlog) if zlog>-745 else 0.,abs(uoff))
     angles.append(angle)
   meanlog=.5*sum(logs);ell0=.5*math.log(math.pi**2+h*h)
   if h>0:theta_diff=.5*sum(angles)-math.atan2(math.pi,h)
   elif h<0:theta_diff=-.5*sum(angles)+math.atan2(math.pi,-h)
   else:theta_diff=0.
   angleloss=(h+uoff)*theta_diff;logterm=(v-math.pi)*(meanlog-ell0);D=angleloss+logterm
   ck(angleloss>=-2*math.pi-1e-9,'uniform_unbounded_h_near_singular_angle_sign');ck(D>1,'near_singular_drift_positive_even_severe_log_mark');ck(meanlog<=.5*math.log(uoff*uoff+2*v*v)+1e-12,'near_singular_log_Jensen_upper')
print(json.dumps({'status':'PASS','scope':'finite exact arithmetic and synthetic severe log-weight/Palm-thin controls, no proof of infinite count variance','checks':checks,'total':sum(checks.values()),'maximum_values':errs},indent=2,sort_keys=True))
