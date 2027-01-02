#!/usr/bin/env python3
"""Independent matrix diagonalization and positive Poisson replay of finite constituents; no asymptotic verification."""
import math, json, collections, sys
import numpy as np
import scipy.linalg as la
import mpmath as mp
if not __debug__: raise RuntimeError("fail closed: optimization forbidden")
cnt=collections.Counter(); err={}
def ck(k,ok):
 if not ok: raise AssertionError(k)
 cnt[k]+=1
def nr(k,a,b,eps):
 x=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));err[k]=max(x,err.get(k,0));ck(k,x<eps)
rng=np.random.default_rng(20270102)
def gen(n,reg):
 x=rng.random(n); 
 if reg==0: t=np.sort(x*2*np.pi)
 elif reg==1: t=2*np.pi*(np.arange(n)+.1*x)/n
 elif reg==2: t=2*np.pi*(np.arange(n)//2+.005*(np.arange(n)%2)+.0001*x)/math.ceil(n/2)
 else: t=np.sort(np.r_[.02*x[:-2],2.42,5.1])
 return (t+.071)%(2*np.pi)
def pmass(a,l,g):
 # Circle arc image by the disk automorphism: derivative equals the exact normalized Poisson kernel.
 f=lambda t:(np.exp(1j*t)-a)/(1-np.conj(a)*np.exp(1j*t))
 u=f(l+g)/f(l)
 return (np.angle(u)%(2*np.pi))/(2*np.pi)
for n in (3,5,7,9,13,21,41):
 for st in range(4):
  for rep in range(5):
   t=np.sort(gen(n,st));laa=np.exp(1j*t);w=rng.exponential(size=n);w/=sum(w)
   v=np.sqrt(w); basis=la.null_space(v[None,:]); C=basis.T@(laa[:,None]*basis); poles=np.r_[0j,la.eigvals(C)]
   ck('simple_closed_and_disk_compression',min(np.diff(np.r_[t,t[0]+2*np.pi]))>0 and max(abs(poles))<1)
   po=(1-abs(poles[:,None])**2)/(abs(laa[None,:]-poles[:,None])**2)
   # Double precision loses relative accuracy in the few genuine widths minuscule against machine epsilon.
   # Refine the nonnormal eigensolver near-boundary seeds in the independent exact cofactor equation.
   mp.mp.dps=62; ml=[mp.exp(mp.j*float(y)) for y in t]; mw=[mp.mpf(float(i)) for i in w]; mw=[x/sum(mw) for x in mw]
   for ai in np.flatnonzero(abs(poles)>.99997):
    z0=mp.mpc(complex(poles[ai]));z=z0
    for _ in range(8):
     f=sum(v/(z-h) for h,v in zip(ml,mw));df=-sum(v/(z-h)**2 for h,v in zip(ml,mw));z-=f/df
     if abs(f)<mp.mpf('1e-39'):break
    ck('high_precision_shallow_cofactor_refinement',abs(z-z0)<mp.mpf('5e-12') and abs(sum(v/(z-h) for h,v in zip(ml,mw)))<mp.mpf('1e-34') and abs(z)<1)
    po[ai]=[float((1-abs(z)**2)/abs(h-z)**2) for h in ml]
   X=w[None,:]*po
   nr('row_marginal',X.sum(1),1,2e-8);nr('column_marginal',X.sum(0),1,2e-8)
   gg=np.diff(np.r_[t,t[0]+2*np.pi]); M=np.array([pmass(a,t,gg) for a in poles]); nr('each_true_gap_complete_turn',M.sum(0),1,8e-6);nr('each_true_pole_total_turn',M.sum(1),1,9e-6)
   b=np.full(n,np.inf);b[1:]=-n*np.log(abs(poles[1:])); 
   for d in (1e-5,1e-4,.001,.02,.1,1.):
    for j in np.flatnonzero(n*gg<1):
     g=n*gg[j];mask=(b>d)
     ck('individual_broad_kernel_small_gap_budget',np.all(M[mask,j]<=5*(g+g*g/d)*po[mask,j]/n+1e-6))
     ck('coefficient_one_gap_lower_budget',M[~mask,j].sum()>=1-5*(g+g*g/d)/(n*w[j])-8e-6)
    nd=(b<=d).sum()
    for s in (.05,.2,.6,1.):
     if d>s*s:continue
     z=d/s**2;alpha=z**(1/3);r=(alpha*d)**.5
     F=sum(n*gg<=s)/n
     chk=F+2*sum(n*w<alpha)/n+8*((d/alpha)**.5/s+r/alpha+d/r)
     ck('fixed_port_upper_budget',nd/n<=chk+1e-8)
# Exact hard gaps of genuine phase: H boundary tail equals absolute Cauchy. Compute by interlacing Cauchy roots at boundary cuts +/-T, not MC.
from scipy.optimize import brentq
for n in (3,5,11,22):
 for a in range(6):
  t=np.sort(gen(n,a%2));w=rng.exponential(size=n);w/=sum(w)
  def k(y):return float(sum(w/np.tan((y-t)/2)))
  for L in (.25,1,7,37):
   outside=0.
   for i in range(n):
    l=t[i]; u=(t[i+1] if i+1<n else t[0]+2*np.pi)
    p=brentq(lambda y:k(y)-L,l+1e-13,u-1e-13);q=brentq(lambda y:k(y)+L,l+1e-13,u-1e-13)
    outside+=p-l+u-q
   nr('exact_Cauchy_angular_tail',outside/(2*np.pi),2*np.arctan(1/L)/np.pi,3e-10)
# High-precision isolated many-spectator doublets, deliberately both severely unbalanced and balanced marks.
mp.mp.dps=90; g=mp.mpf('1e-10');co=[]
for n in (3,5,11,41):
 for v1,v2 in ((1,1),(3,7),(1,100),(500,1)):
  th=[-g/(2*n),g/(2*n)]+[2*mp.pi*(1+i)/(n-1)+mp.mpf('.01') for i in range(n-2)]; lam=[mp.exp(mp.j*t) for t in th]; w=list(map(mp.mpf,[v1,v2]+[1+i%3 for i in range(n-2)]));w=[x/sum(w) for x in w]
  F=lambda z:w[0]*(z-lam[1])+w[1]*(z-lam[0])+(z-lam[0])*(z-lam[1])*sum(w[i]/(z-lam[i]) for i in range(2,n))
  q=(w[0]*lam[1]+w[1]*lam[0])/(w[0]+w[1]); z=mp.findroot(F,(q,q+g**2)); expect=w[0]*w[1]/(2*n*(w[0]+w[1])**3);rat=-n*mp.log(abs(z))/(g*g*expect)
  co.append(float(abs(1-rat)));ck('true_doublet_spectator_independent_width',abs(rat-1)<mp.mpf('1e-8'))
# Exact formula for periodic arrays; derive by compression eigensystem rather than diagonalizing Schur transfer.
for q in range(2,14):
 n=2*q;w=np.ones(n)/n;v=np.sqrt(w);basis=la.null_space(v[None,:])
 for g0 in (.011,.2,.6):
  lab=np.exp(1j*(2*np.pi*(np.arange(n)//2)/q+((np.arange(n)%2)-.5)*g0/n));p=la.eigvals(basis.T@(lab[:,None]*basis));out=np.sort(abs(p))[-q:];tar=-2*math.log(math.cos(g0/4));nr('periodic_half_exact_resonance_depth',-n*np.log(out),tar,4e-11)
print(json.dumps({'scope':'finite actual-compression and adversarial constituents only','counts':dict(cnt),'max_residuals':err,'max_doublet_relative_error':max(co),'seed':20270102},sort_keys=True,indent=2))
