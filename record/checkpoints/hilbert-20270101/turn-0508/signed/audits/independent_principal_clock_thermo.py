#!/usr/bin/env python3
if not __debug__: raise RuntimeError('No -O/-OO')
import math,json,numpy as np
from scipy.integrate import quad
R=np.random.default_rng(6253033)
def req(t,s):
 if not t: raise ValueError(s)
def phi(a):
 k=np.arange(1,max(2,int(38/a)+1));return float(np.sum(np.log1p(-np.exp(-a*k))))
def circ(t,theta):
 a=(theta+math.pi)%(2*math.pi)-math.pi; l=np.arange(-25,26);return float(math.sqrt(2*math.pi/t)*np.exp(-(a+2*math.pi*l)**2/(2*t)).sum())
def cov(n,t,k):
 j,h=divmod(k,n);v=n-(n-h)*math.exp(-t*k*j)-h*math.exp(-t*k*(j+1));mu=0.
 if h==0:
  # stable positive exponential sum over all residue means, no subtracting two hyperbolics
  r=np.arange(-(n//2),n//2+1);mu=float(np.exp(-t*(k*k-2*k*r)/(2*n)).sum())
 return v,mu
def theo_ent(n,t):
 k=np.arange(1,1+max(2,int(39/t)));z=-phi(t)
 for h in k:
  v,m=cov(n,t,int(h));z-=(v+m*m)*math.exp(-t*h)/(h*(-math.expm1(-t*h)))
 return z
def eA(A):
 def f(x):
  if x<1:return math.exp(-A*x)
  j=math.floor(x);h=x-j;v=1-(1-h)*math.exp(-A*x*j)-h*math.exp(-A*x*(j+1))
  return v*math.exp(-A*x)/(x*(-math.expm1(-A*x)))
 i=sum(quad(f,l,l+1,epsabs=2e-13)[0] for l in range(max(2,math.ceil(34/A))));ms=0
 for j in range(1,100):
  m=(math.exp(-A*j*(j-1)/2)-math.exp(-A*j*(j+1)/2))/(A*j);ms+=m*m*math.exp(-A*j)/(j*(-math.expm1(-A*j)))
 return math.pi**2/(6*A)-i-ms
nsig=ntrace=nsmall=nprof=nint=0;worst=0
for n in (3,5,7):
 r=np.arange(-n//2+1,n//2+1);xx=2*math.pi*np.arange(n)/n
 for t in (1.3,2.1,3.8,6.):
  for rep in range(8):
   y=2*math.pi*(np.arange(n)+R.uniform(-.25,.25,size=n))/n; gy=np.linalg.det(np.exp(1j*np.outer(r,y)));alpha=[]
   for q in r:
    lev=q+n*np.arange(-30,31); alpha.append(np.exp(-t*(lev*lev-q*q)/(2*n))@np.exp(1j*np.outer(lev,y)))
   A=np.linalg.det(np.array(alpha))/gy;ks=np.arange(1,1+math.ceil(33/t));ps=np.exp(1j*np.outer(ks,y)).sum(axis=1);B=circ(t,y.sum())*math.exp(-phi(t)-float(np.sum(abs(ps)**2*np.exp(-ks*t)/(ks*(-np.expm1(-ks*t))))));worst=max(worst,abs(A-B))
   req(abs(A-B)<2e-9*max(1,B),'full independent affine determinant / Gaussian trace potential');nsig+=1
  # Direct non-orthogonal projection on a finite Fourier lattice with explicit k-shifts.
  for k in range(1,4*n+3):
   alias=lambda i,j: math.exp(-t*(i*i-j*j)/(2*n)) if (i-j)%n==0 else 0.
   t2=sum(alias(int(i+k),int(j))*alias(int(j-k),int(i)) for i in r for j in r);m=sum(alias(int(i-k),int(i)) for i in r);v0,u0=cov(n,t,k)
   req(abs(n-t2-v0)<1e-12 and abs(m-u0)<1e-12,'all Fourier slots including exact multiples');ntrace+=1
# Fully integrate true U(3) eigenangle entropy vs analytic Fourier-mean formula. Class weights from Vandermonde not iid angles.
n=3;grid=29;ang=2*math.pi*np.arange(grid)/grid;ph=list(phi(t) for t in (1.2,1.8,2.7));ts=(1.2,1.8,2.7);tot=np.zeros((3,4));
from itertools import combinations
for inds in combinations(range(grid),3):
 y=ang[list(inds)];z=np.exp(1j*y);w=abs((z[1]-z[0])*(z[2]-z[0])*(z[2]-z[1]))**2/grid**3;ks=np.arange(1,35);pr=abs(np.exp(1j*np.outer(ks,y)).sum(axis=1))**2
 for j,t in enumerate(ts):
  lf=-ph[j]-float(np.sum(pr*np.exp(-ks*t)/(ks*(-np.expm1(-ks*t)))));c=circ(t,y.sum());g=math.exp(lf);tot[j]+=w*np.array([g,g*lf,g*c,g*c*(lf+math.log(c))]);nint+=1
for j,t in enumerate(ts):
 target=theo_ent(n,t);hc=quad(lambda u: circ(t,u)*math.log(circ(t,u)),0,2*math.pi)[0]/(2*math.pi)
 req(max(abs(tot[j]-[1,target,1,target+hc]))<2e-7,'exact ordinary Shannon not chi square');nsmall+=1
for A in (.43,.9,1.8,3.3,6.1):
 e=eA(A);ener=[]
 for n in (101,241,601):
  t=A/n;nf=theo_ent(n,t)/n;ener.append(abs(nf-e));req(ener[-1]<.053,'real fixed-age thermodynamic law');nprof+=1
 req(ener[-1]<ener[0],'fixed A convergence diagnostic')
print(json.dumps(dict(status='PASS finite checks only',affine_theta_likelihoods=nsig,genuine_alias_covariance_and_mean=ntrace,angular_entropy_weighted_triples=nint,complete_Shannon_integrals=nsmall,thermodynamic_profiles=nprof,max_theta_error=round(float(worst),14)),sort_keys=True,indent=2))
