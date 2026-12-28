#!/usr/bin/env python3
"""Independent coefficient-norm and periodization checks. No unspecified asymptotic constant tested."""
import numpy as np
import mpmath as mp
import math,json
mp.mp.dps=75

def need(ok,s):
 if not ok: raise ArithmeticError(s)

def costs(x):
 n=len(x);Z=[mp.exp(2j*mp.pi*mp.mpf(float(t))/n) for t in x];out=[]
 for i,z in enumerate(Z):
  coeff=[mp.mpf(1)];d=mp.mpf(1)
  for j,zz in enumerate(Z):
   if i!=j:
    coeff=[-zz*coeff[0]]+[coeff[k-1]-zz*coeff[k] for k in range(1,len(coeff))]+[coeff[-1]];d*=abs(z-zz)
  out.append(mp.sqrt(n*sum(abs(v)**2 for v in coeff))/d)
 return out

def costbudget(n): return max(mp.mpf(1),mp.factorial(n-1)/mp.pi**(n-1)) if n else 0

def g(x):
 a=.25;u=2*np.pi*x;v=a*u;small=abs(v)<.021;I=np.empty_like(x,dtype=float);I[small]=a*(1/3-v[small]**2/60+v[small]**4/2520);v1=v[~small];I[~small]=2*a*(v1-np.sin(v1))/(v1**3)
 return 32*np.exp(3j*np.pi*x)*I

def V(x):
 n=len(x);m=np.arange(int(1.25*n),int(1.75*n)+1);w=16*np.maximum(1-4*abs(m/n-1.5),0)**2;return np.sum(w*abs(np.exp(2j*np.pi*np.outer(m,x)/n).sum(axis=1))**2)/n**2

def checks():
 rng=np.random.default_rng(591307);bc=tc=hc=near=0;worst=0.;closest=[]
 for n in (3,7,12,16,24):
  for typ in range(4):
   if typ==0:x=np.arange(n)+.137 if n else []
   elif typ==1:x=np.sort((np.arange(n)+.07*rng.uniform(-1,1,n))%n)
   elif typ==2:x=np.sort(rng.uniform(0,n,n))
   else:x=np.sort(np.r_[rng.uniform(.02,.77,min(12,n-1)),rng.uniform(1,n,n-min(12,n-1))])
   costs0=costs(x);S=sum(costs0)/n;E=max(mp.mpf(0),S-1);alpha=mp.sqrt(3)/mp.pi-mp.mpf(1)/4
   gaps=np.diff(np.r_[x,x[0]+n]);defect=np.mean(np.maximum(1-gaps,0)**2)
   need(defect<=float(mp.pi**2*E/2)+1e-12,'mean compressed gap drift')
   need(np.mean(abs(gaps-1))<=float(mp.sqrt(2)*mp.pi*mp.sqrt(E))+1e-12,'absolute gap deficit')
   for off in (0,.125,.25,.5,.75,.9375):
    z=np.floor((x+off)%n).astype(int);counts=np.bincount(z,minlength=n)
    need(sum(c*costbudget(int(c)) for c in counts)<=n*S+mp.mpf('1e-11'),'factorial bin budget via independent Lagrange coefficient norm')
    need(sum(int(c)**2 for c in counts if c>=10)<=4*n*E/alpha+mp.mpf('1e-11'),'dense bin energy budget')
    hc+=(max(counts)>=10);bc+=1
   # Test the Poisson formula independently against the actual weighted trace sum.
   R=14000;kk=np.arange(-R,R+1);j=np.arange(n)[:,None];jj=j+kk;diff=x[jj%n]+n*(jj//n)-x[:,None];approx=float(np.sum(g(diff)).real/n);actual=V(x);erro=abs(approx-actual);worst=max(worst,erro)
   need(erro<.0009,'direct trace vs explicit tent Poisson reconstructions');tc+=1
   if typ==0:need(actual<1e-23,'exact clock one-sided band negative control')
 # A discontinuous factorial statistic is not a continuous test: no exact gap-one
 # in generic periodic jittered clocks, while mean inverse cost tends to one.
 n=13
 for amp in (.02,.005,.001,.0002):
  x=np.arange(n)+amp*np.cos(1.32*np.arange(n)+.71); a=float(sum(costs(x))/n-1);closest.append(a)
  need(np.min(abs(np.diff(np.r_[x,x[0]+n])-1))>0,'non-continuity of exact separation test');near+=1
 need(all(p>q for p,q in zip(closest,closest[1:])),'near-clock true cost decreases')
 return dict(high_precision_shifted_bin_budgets=bc,occupancies_above_nine=int(hc),tent_fourier_periodization_cases=tc,max_truncation_error=worst,jittered_clock_boundary_countercontrols=near,smallest_observed_cost_excess=closest[-1])
if __name__=='__main__': print(json.dumps(checks(),sort_keys=True))
