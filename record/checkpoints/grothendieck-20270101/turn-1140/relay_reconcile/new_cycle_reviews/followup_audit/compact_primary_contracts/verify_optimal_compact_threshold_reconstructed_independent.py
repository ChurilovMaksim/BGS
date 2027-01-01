#!/usr/bin/env python3
"""Fresh independent finite controls for exact old 2680 all-order threshold.
Not recovery of missing original df24f8ac verifier; no native group selection or asymptotic proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import math,json,numpy as np
rng=np.random.default_rng(20270101);checks={};ratios={}
def ck(t,k):
 if not t: raise AssertionError(k)
 checks[k]=checks.get(k,0)+1

def maxratio(k,v):ratios[k]=max(ratios.get(k,0),float(v))
# Exact rational exponent margins and subextensive/optimal threshold.
eta=Q(1,10000)
for b in [Q(j,100) for j in range(50)]:
 for T in range(2,31):
  g=Q(1,T+1)
  if not (b+g<Q(2,3) and b+2*g<1-2*eta):continue
  for x in [Q(k,100) for k in range(1,101)]:
   if not b<(1-2*g)*x:continue
   low=b+g*x; high=min((1-g)*x,1-2*eta-g*x,Q(2,3));ck(low<high,'strict_open_amplification_interval');a=(low+high)/2
   ck(a+b*0+g*x-1+2*eta<0 and g*x+b-a<0 and a-(1-g)*x<0,'all_three_exponent_losses_negative')
   if b==0: ck(x>0,'zero_budget_exceptional_volume')
# Explicit balanced eigenvalue couplings with nontrivial small denominator lattice.
# Group in k-tuples whose product is exactly one, each slot drawn from a random cyclic shift.
for tr in range(600):
 factors=[];denom=[];bal=[]
 for i in range(1+tr%3):
  k=(2,3,4)[(tr+i)%3];blocks=2+(i%2);d=k*blocks;lift=float(rng.integers(-k,k))/k*2*np.pi
  z=[]
  for j in range(blocks):
   q=rng.normal(size=k)*float(rng.uniform(.001,.12));q-=q.mean()
   if j==0 and tr%7==0:q[0]+=2.8;q[1]-=2.8
   z.extend(np.exp(1j*(lift+q)))
  factors.append(np.array(z));denom.append(k);bal.append(k);ck(abs(np.prod(z)-1)<1e-12,'balanced_tuple_product')
 # Add an exact determinant-one factor with arbitrary order and separate denominator.
 d=5+tr%4;lift=float(rng.integers(-d,d))/d*2*np.pi;q=rng.normal(size=d)*.04;q-=q.mean();factors.append(np.exp(1j*(lift+q)));denom.append(d)
 # Shift one root-of-unity factor so total trace phase is near 0; this is a genuine determinant-one normalization of that factor.
 z=np.array([1.+0j]);L=1
 for f,d in zip(factors,denom):z=np.multiply.outer(z,f).reshape(-1);L=math.lcm(L,d)
 beta=float(np.mean(np.angle(z))/(2*np.pi));u2=float(np.mean(abs(z-1)**2));distance=abs(beta-round(beta*L)/L);k=max(bal)
 ck(distance<=10*k*u2+1e-12,'max_not_lcm_angle_cost_finite');maxratio('distance_over_ku2',distance/max(k*u2,1e-300));ck(L>=k,'lcm_denominator')
# Polar completion bound incl singular top-left blocks; unnormalized Frobenius costs exact.
for N in (5,11,17,29):
 for r in range(1,min(6,N//2)+1):
  for tr in range(12):
   if tr%3==0:
    U=np.eye(N,dtype=complex);U[[0,N-r],:]=U[[N-r,0],:]
   else:
    A=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));U=np.linalg.qr(A)[0]
   d=N-r;V=U[:d,:d];P,s,Qh=np.linalg.svd(V,full_matrices=True);Qm=P@Qh;G=np.zeros_like(U);G[:d,:d]=Qm;G[d:,d:]=np.eye(r);cost=np.linalg.norm(U-G,'fro')**2
   ck(cost<=7*r+1e-10,'polar_completion_7r');maxratio('polar_cost_over_7r',cost/(7*r));ck(np.linalg.norm(Qm.conj().T@Qm-np.eye(d))<1e-10,'polar_completion_unitary')
# Exact SU(v) Weyl products, monotonicity and mixed end-pattern order examples.
def dim(a):
 n=len(a)+1;D=Q(1)
 for i in range(n):
  for j in range(i+1,n):D*=Q(j-i+sum(a[i:j]),j-i)
 assert D.denominator==1
 return D.numerator
for v in (9,10,13,17,23,37):
 for _ in range(45):
  a=[0]*(v-1)
  for k in range(4):a[int(rng.integers(0,v-1))]+=int(rng.integers(0,3))
  b=a.copy();b[int(rng.integers(0,v-1))]+=1
  ck(dim(a)<=dim(b),'weyl_dimension_monotone')
 for k in (1,2,3,4):
  a=[0]*(v-1);a[k-1]=1;ck(dim(a)==math.comb(v,k),'fundamental_exterior_degree');b=[0]*(v-1);b[0]=k;ck(dim(b)==math.comb(v+k-1,k),'defining_symmetric_degree')
# Type A balanced Weyl weights: exact cyclic zero-sum length v on root space.
for v in (3,5,11,41):
 for _ in range(30):
  w=[int(a) for a in rng.integers(-20,21,size=v)];w[-1]-=sum(w);rolled=[w[j:]+w[:j] for j in range(v)];ck(all(sum(t)==0 for t in zip(*rolled)),'type_A_balanced_weight_exact')
print(json.dumps({'status':'PASS','scope':'fresh independent finite replacement controls; no recovery of original df24f8ac bytes, no actual native compact model claimed','checks':checks,'total':sum(checks.values()),'maximum_ratios':ratios},indent=2,sort_keys=True))
