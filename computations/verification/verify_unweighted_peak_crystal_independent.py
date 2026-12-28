#!/usr/bin/env python3
"""Independent exact Newton/power and numerical common-origin crystal checks."""
from fractions import Fraction as Q
import math,json,numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

def need(ok,why):
 if not ok: raise ArithmeticError(why)

def exact():
 checked=prefix=0
 for n in (19,33,41,65,123):
  for power in (1,3):
   a=Q(2,7);coef=[Q(0)]*(n+1);coef[0]=coef[n]=1
   for j in range(power+1):
    exp=(n-power+2*j)//2;coef[exp]=2*a*Q(math.comb(power,j),2**power)
   pk=[(Q(2*d,n)-1)*c for d,c in enumerate(coef)];back=[Q(n)*q/(2*d-n) for d,q in enumerate(pk)];need(back==coef,'exact inverse odd coefficients')
   a0=sum(c*c for c in coef[1:n]);b0=sum(c*c for c in pk[1:n]);
   if power==1:need(a0==n*n*b0,'unit-root-admissible central sharp amplification')
   u=[Q(0)]
   for m in range(1,2*n):
    m0=min(m,n);v= -sum(coef[n-j]*u[m-j] for j in range(1,min(m-1,n)+1));v-=m*coef[n-m] if m<=n else 0;u.append(v)
    if m<(n-power)/2:need(v==0,'native scale comparator long exact prefix');prefix+=1
   checked+=n+1
 return checked,prefix

def num():
 def energy(a,p):return 16*quad(lambda s: (3*(a*np.cos(np.pi*s)**p)-4*(a*np.cos(np.pi*s)**p)**3)**2,0,1,epsabs=1e-14)[0]
 aa=[];cur=0;worst=0.;last=[];amps=[]
 for pp in (1,3):
  a=brentq(lambda a:energy(a,pp)-8/3,0,.5);amps.append(a);errs=[]
  def h(s):return a*np.cos(np.pi*s)**pp
  def dh(s):return -np.pi*a*pp*np.cos(np.pi*s)**(pp-1)*np.sin(np.pi*s)
  for n in (19,41,83,165,331):
   j=np.arange(n);x=np.array([brentq(lambda t:np.cos(np.pi*t)+h(t/n),i,i+1,xtol=5e-14) for i in j]);y=np.array([brentq(lambda t:-np.pi*np.sin(np.pi*t)+dh(t/n)/n,i-.2,i+.2,xtol=5e-14) for i in j]);
   dig=np.arcsin(h(j/n))/np.pi;need(np.max(abs(x-j-.5-(-1.)**j*dig))<1.6/n,'uniform two-crystal local offsets');need(np.max(abs(y-j))<1/n,'unweighted peak collapse')
   xi=np.r_[x,x[0]+n];requireg=np.min(np.diff(xi));need(requireg>.5,'uniform local counting bound on chosen amplitudes')
   m=np.arange(int(1.25*n),int(1.75*n)+1);w=16*np.maximum(1-4*abs(m/n-1.5),0)**2;v=np.sum(w*abs(np.exp(2j*np.pi*np.outer(m,x)/n).sum(axis=1)/n)**2);errs.append(abs(v-8/3));
   # Obtain W directly from the independent csc² formula for each gap maximum.
   W=n*n/np.sum(np.sin(np.pi*(y[:,None]-x)/n)**(-2),axis=1);approx=1+(-1.)**j*h(j/n);err=np.max(abs(W-approx));need(err<20/n**2,'true curvature retains envelope lost by positions');cur+=n;worst=max(worst,float(n*n*err))
  need(errs[-1]<errs[0]/10,'raw band energy approaches matched target');last.append(errs[-1])
 # A fixed small gap-near-one probability separates the first- and third-order zero envelopes.
 grid=(np.arange(100000)+.17)/100000;probs=[]
 for p,a in zip((1,3),amps):probs.append(np.mean(abs(2*np.arcsin(a*np.cos(np.pi*grid)**p)/np.pi)<.001))
 need(probs[1]>5*probs[0],'different limiting root laws at equal canonical energy')
 return cur,worst,probs,last
if __name__=='__main__':
 a,b=exact();c,d,e,f=num();print(json.dumps(dict(exact_odd_coefficients=a,exact_Newton_zero_prefix_values=b,direct_critical_curvature_marks=c,max_scaled_curvature_approximation_error=d,distinguishing_gap_window_probabilities=e,canonical_errors_at_largest_dimension=f),sort_keys=True))
