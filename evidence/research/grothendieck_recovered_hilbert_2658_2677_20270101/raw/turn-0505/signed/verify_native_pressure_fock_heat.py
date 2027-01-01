#!/usr/bin/env python3
"""True Weyl alternants vs two independent mixed-character and Fock-norm formulae."""
if not __debug__: raise RuntimeError('No -O/-OO')
import math,cmath,json
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from collections import defaultdict
import numpy as np
R=np.random.default_rng(413817)
def req(t,s):
 if not t: raise ValueError(s)
@lru_cache(None)
def parts(n,b=None):
 if n==0:return [()]
 return [(a,)+p for a in range(min(n,b or n),0,-1) for p in parts(n-a,a)]
def transpose(p):return tuple(sum(a>=k for a in p) for k in range(1,max(p,default=0)+1))
def sub(mu,la):return len(mu)<=len(la) and all(t<=s for t,s in zip(mu,la))
def hk(ps):
 h=[1+0j]
 for j in range(1,len(ps)+1):h.append(sum(ps[k-1]*h[j-k] for k in range(1,j+1))/j)
 return h
def skew(la,mu,h):
 if not sub(mu,la):return 0j
 if not la:return 1+0j
 a=len(la);m=mu+(0,)*(a-len(mu));ii=np.arange(a); idx=np.array(la)[:,None]-np.array(m)[None,:]-ii[:,None]+ii[None,:]
 return np.linalg.det(np.where(idx>=0,np.array(h)[np.maximum(0,idx)],0))
def mixed(ax,bx,h):
 return sum((-1)**d*skew(ax,nu,h)*skew(bx,transpose(nu),np.conj(h)) for d in range(min(sum(ax),sum(bx))+1) for nu in parts(d))
# independent normal-ordered contraction gives a norm diagonal via product of 1-dimensional complex Hermites
def herm(m,n,z):return sum((-1)**k*math.comb(m,k)*math.comb(n,k)*math.factorial(k)*z**(m-k)*z.conjugate()**(n-k) for k in range(min(m,n)+1))
def he_degree(ps,D):
 c=np.zeros(D+1);c[0]=1
 for j in range(1,D+1):
  z=ps[j-1]/math.sqrt(j);u=np.zeros(D+1)
  for n in range(D//j+1):
   for m in range(D//j+1-n):u[j*(n+m)]+=abs(herm(m,n,z))**2/(math.factorial(m)*math.factorial(n))
  c=np.convolve(c,u)[:D+1]
 return c
nweyl=nwick=ncas=nmodes=nmixed=0;worst=0;D=6
for n in (3,4,5,7):
 for rep in range(4):
  th=2*math.pi*(np.arange(n)+R.uniform(-.26,.26,size=n))/n;x=np.exp(1j*th); ps=[np.sum(x**j) for j in range(1,2*D+4)]; h=hk(ps); wc=np.zeros(D+1)
  den=np.linalg.det(x[:,None]**np.arange(n-1,-1,-1)[None,:]); right=[]
  for d in range(D+1):
   for i in range(d+1):
    for ax in parts(i):
     for bx in parts(d-i):
      v=mixed(ax,bx,h);wc[d]+=abs(v)**2;nmixed+=1
      if len(ax)+len(bx)>n:continue
      lam=np.array(ax+(0,)*(n-len(ax)-len(bx))+tuple(-p for p in bx[::-1]),dtype=int)
      v2=np.linalg.det(x[:,None]**(lam+np.arange(n-1,-1,-1))[None,:])/den
      e=abs(v-v2);worst=max(worst,e);req(e<7e-10,'rational Weyl vs true skew composite');nweyl+=1
      for m in (-2,0,1):
       lv=lam+m; m0=int(lv[(n-1)//2]);b=int(np.sum(lv-m0))/n;g=lv[:-1]-lv[1:];j0=np.minimum(np.arange(1,n),np.arange(n-1,0,-1));size=j0@g
       cas=np.sum(lv**2+(n+1-2*np.arange(1,n+1))*lv)/n
       req(cas+1e-12>=(m0+b)**2+max(size/2,size-size**2/n),'two-tier Casimir');ncas+=1
  gh=he_degree(ps,D);req(np.max(abs(wc-gh))<1e-8,'complete degree Mehler diagonal coefficient');nwick+=D+1
  cases=[((2,),(2,)),((2,),(1,1)),((1,1),(2,)),((1,1),(1,1))];lv=sum(mixed(ax,bx,h) for ax,bx in cases); u=abs(ps[0])**2
  req(abs(lv-(u*u-4*u+2))<5e-10 and abs(mixed((1,),(1,),h)-(u-1))<5e-10,'first true balanced sectors');nmodes+=2
# Bound log diagonal M_r for both trace caps, distinguish subexponential cost vs uniform bound.
ntails=ncomb=0;recs=[]
for a in (1.3,1.6,2.,2.3):
 for ratio in (1.001,1.025,1.18,1.7):
  t0=2*math.log(a)*ratio; r0=math.exp(-t0/2);r1=(r0+1/a)/2;delta=.5*(1-2*math.log(a)/t0); r=math.exp(-t0*(1-delta)); rp=(r+1/a**2)/2
  eta=(max(0.,2+math.log(r1)/math.log(a))+1)/2;req(0<eta<1 and r1*a**(2-eta)<1 and 0<r<rp<a**-2,'admissible sharp physical time window')
  for n in (25,99,501,3071,100001):
   j=np.arange(1,1200); dec=np.minimum(2*j*math.log(a),2*math.log(n));s1=np.sum(np.exp(j*math.log(r1)+dec)/j)
   bound=n**eta*(-math.log1p(-r1*a**(2-eta)));req(s1<=bound+1e-9,'degree-macroscopic true interpolation');ntails+=1
for a in (1.37,1.71,2.1,2.39):
 for k in (21,41,71,101):
  A=Fraction(str(a)); nb=(A**k)//k; n=k*(nb if nb%2 else nb-1);req(n<=A**k and n%k==0 and n%2==1,'odd physical comb');t=1.13*math.log(a);j=np.arange(k);v=t*k*(k-1-2*j)/(2*n);amp=n*math.exp(-k*t/2)*float(np.exp(-v).mean());req(amp>=n*math.exp(-k*t/2)*(1-2e-15),'genuine heat hook lower');ncomb+=1
# Literal first tower member: physical trace and adjoint first spectral coefficient, without binary rounding away the kick.
import mpmath as mp
mp.mp.dps=238;nn=41;half=(nn+1)//2;ii=mp.j; rt=lambda q:(1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q));a0={};roots=[mp.exp(2j*mp.pi*j/nn) for j in range(nn)];iv=pow(8,-1,nn)
for i in range(nn):
 q=mp.mpf(i)/nn;a0[i,i]=mp.cos(14*mp.pi*q)+rt(q)/10+rt(q)*mp.sin(2*mp.pi*q)/100-mp.mpf(1)/10;h=(i+1)%nn;a0[i,h]=rt(mp.mpf((i+half)%nn)/nn)*(-3-4*ii)/1000;a0[h,i]=mp.conj(a0[i,h])
mm=lambda k,l:roots[(-iv*(3*k*k-2*k*l+3*l*l))%nn]/mp.sqrt(nn)
aa=defaultdict(lambda:mp.mpc(0));arows=defaultdict(list)
for (i,j),v in a0.items():arows[i].append((j,v))
for (i,j),v in a0.items():
 for l,w in arows[j]:aa[i,l]+=v*w
eta=nn*mp.mpf('1e-80'); bare=sum(mm(i,i) for i in range(nn));true=bare+ii*eta*sum(v*mm(j,i) for (i,j),v in a0.items())-eta**2/2*sum(v*mm(j,i) for (i,j),v in aa.items());normA=max(sum(abs(v) for j,v in arows[i]) for i in range(nn));rem=nn*(eta*normA)**3*mp.exp(eta*normA)/6
adj=abs(true)**2-1; req(abs(abs(bare)**2-1)<mp.mpf('1e-232') and rem<mp.mpf('1e-227') and abs(adj)>mp.mpf('1e-162') and abs(adj)>1e12*rem,'literal native pressure spectral coefficient'); root_check=dict(adjoint_41=mp.nstr(adj,24),rigorous_taylor_remainder_bound=mp.nstr(rem,7))
print(json.dumps(dict(literal_native_first_trace=root_check,status='PASS; finite checks, not asymptotic proof',true_rational_character_Weyl=nweyl,all_universal_bipartition_values=nmixed,independent_mehler_exact_grade_sums=nwick,casimir_two_region=ncas,unrotated_and_balanced_mode_checks=nmodes,macro_tails_both_caps=ntails,below_threshold_actual_comb_moments=ncomb,worst_Weyl_absolute_error=round(float(worst),14)),sort_keys=True,indent=2))
