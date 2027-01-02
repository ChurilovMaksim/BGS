"""Finite exact Prouhet cancellations, physical cotangents, and conditional costs. No finite replay certifies a field limit."""
import json, math, collections, itertools
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from scipy.special import expit
C=collections.Counter();E={};mp.mp.dps=140;g=np.random.default_rng(59146)
def ck(k,t):
 if not t:raise ValueError(k)
 C[k]+=1
def err(k,x,m):
 v=float(abs(x));E[k]=max(E.get(k,0),v);ck(k,v<m)
for r in range(2,11):
 n=r-1;M=2**n;J=M//2;sg=[1-2*(l.bit_count()%2) for l in range(M)];d=2*mp.pi;m0=3*J+(3*J%2==0);P=2*mp.pi*m0;B=2*math.factorial(n)*2**(n*(n-1)//2)*d**n/P**r
 ck('odd_physical_block_budget',m0%2==1)
 for e in range(n): ck('exact_cancelled_spatial_moments',sum(z*l**e for l,z in enumerate(sg))==0)
 exact=math.factorial(n)*2**(n*(n-1)//2)
 ck('exact_leading_multipole',sum(z*l**n for l,z in enumerate(sg))==(-1)**n*exact)
 for bit in (1,-1):
  vals=[(3+bit*t)//2 for t in sg];ck('actual_integer_shapes',set(vals)=={1,2} and sum(vals)+(3*J%2==0)==m0)
  ck('balanced_gamma_likelihood_pairs',vals.count(2)==vals.count(1)==J)
 # Evaluate actual f(V+Pj+d*l), not just an expression for its first moment.
 for j in [10**4,-10**4,10**7,-10**7]:
  V=mp.mpf('.767');u=V+P*j; a=mp.fsum(s*(u+l*d)/(1+(u+l*d)**2) for l,s in enumerate(sg))
  rat=2*abs(a)*abs(j)**r/B
  err('high_precision_actual_cold_kernel_asymptotic',rat-1,.001)
  # Negate a single sign: an uncancelled 1/x term remains, unlike the physical compensated array.
  bad=a-2*sg[0]*u/(1+u*u);err('uncompensated_adverse_leading_charge',bad*u+2,.001)
 for q in range(1,11):
  ck('multinomial_derivative_gevery_bound',math.factorial(r*q+r-1)<=r**(r*(q+1))*math.factorial(q+1)**r)
 for h in range(1,7):
  # Direct optimization of polynomialized Tauberian transform at t=(K/r/e)^(r/(r-1)), using t=u^r.
  u=mp.mpf(h)*3/7;K=mp.mpf('1.2916');ep=K/(r*u**(r-1));G=(r-1)*(K/r)**(mp.mpf(r)/(r-1))
  err('edge_saddle_constant',ep**(mp.mpf(1)/(r-1))*(-ep*u**r+K*u)-G,1e-115)
 if r<=6:
  L=7;N=L*m0; jk=np.arange(L);jk=np.where(jk>L//2,jk-L,jk);v=.309;z=.16+4.4j;A=np.r_[np.arange(M),M] if (3*J%2==0) else np.arange(M)
  x=(v+2*np.pi*m0*jk[:,None]+2*np.pi*A[None,:]).ravel();mu=np.ones((L,len(A)))*1.5
  if len(A)>M:mu[:,-1]=1.
  bits=g.choice([-1,1],L);sh=mu.copy();sh[:,:M]+=.5*bits[:,None]*np.array(sg)
  K=1j/N/np.tan((z-x)/(2*N));base=(1j/m0*np.sum(mu[0]/np.tan((z-v-2*np.pi*A)/(2*m0))))
  err('actual_physical_periodic_baseline',mu.ravel()@K-base,2e-13)
  for rep in range(4):
   G=g.gamma(sh);phase=np.exp(1j*x/N);q=np.exp(1j*z/N)
   val=np.dot(G.ravel()/G.sum(),(phase+q)/(phase-q))
   err('true_disk_cayley_global_field',val-N/G.sum()*(base+((G-mu).ravel()@K)),2e-12)
   for i in range(L):
    # Independent full product densities, common Gamma factors remove only if complete site mask respected.
    lu=np.log(G[i,:M]);odds=(sum(lu[l]for l in range(M) if sg[l]>0)-sum(lu[l]for l in range(M)if sg[l]<0))
    ar=[(u,w)for u,w in zip(lu[np.array(sg)==1],lu[np.array(sg)==-1])]
    err('full_block_odds_equals_paired_replica_observations',odds-sum(a-b for a,b in ar),4e-13)
print(json.dumps({'scope':'finite exact cancellation plus actual true matrix-valued-resolvent scalar block checks; not a full formalization','counts':dict(sorted(C.items())),'total':sum(C.values()),'maximum_errors':E},sort_keys=True,indent=2))
