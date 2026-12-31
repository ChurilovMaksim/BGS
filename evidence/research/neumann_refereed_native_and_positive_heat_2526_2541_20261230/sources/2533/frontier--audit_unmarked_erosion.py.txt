#!/usr/bin/env python3
"""Independent finite all-pair/graph counterexample search and directed native constants."""
import itertools, math,json
import numpy as np
from fractions import Fraction as F
from collections import Counter
import scipy.linalg as la
C=Counter();E={};R=np.random.default_rng(411223)
def ck(b,k):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def err(x,k,t=1e-10):
 E[k]=max(abs(float(x)),E.get(k,0));ck(abs(x)<t,k)
def count(x,v):return sum(min(abs(a-b)%(2*np.pi),(-abs(a-b))%(2*np.pi))<=v for i,a in enumerate(x) for b in x[i+1:])
# Native finite endpoints with rational bounds; no N-dimensional allocation at huge levels.
for n in range(1,26):
 N=41**n;T=5*N//41
 strat=[(T//41**j-(T//41**(j+1) if j+1<n else 0),8*(j+1)) for j in range(n)]
 sumr=sum(cnt*r for cnt,r in strat)+1; sumr2=sum(cnt*r*r for cnt,r in strat)+16*n+1
 ck(sumr==N and sumr2==(42*N-37)//5,'exact_native_multiplicity_layers')
 width=F(16*N*N,5*10**80)
 ck(width<14 and F(82*314,500)-width>35,'native_exact_component_wide_cut')
 if n<=23:
  ck(width<F(1,10**5) and (sumr2-N)//2==37*(N-1)//10,'native_initial_exact_complete_pair_count')
  ck(F(4,5)*(N-T)==F(144*N,205),'exact_native_lost_pair_fraction')
ck(50*41*math.exp(-math.pi*41/8)<1/24,'worst_actual_centered_thermal_tail')
ck(math.sqrt(2/math.pi)*math.sqrt(32)*math.pi/2<8 and 27*(8/math.pi)**4*.01**2<.137,'Gaussian_constants')
ck(.008*15+.137/41<1/8,'uncapped_failure_each')
q=F(22,10**5);ck(q/(1-q)<F(1,4000) and math.sqrt(2/math.pi)*math.sqrt(32*185)/4000<1/50,'single_direction_finite_failure')
# True globally counted pairs under bounded block rotations; include inactive singletons and high-rank clusters.
for N in [41,101,239]:
 for rep in range(30):
  sizes=[2,3,7,2,1];cent=np.arange(len(sizes))*(51/N);theta=[];out=[];ranks=[]
  for j,k in enumerate(sizes):
   old=cent[j]+np.linspace(-.5e-5/N,.5e-5/N,k);theta.extend(old)
   if k==1:out.extend(old);ranks.append((k,0));continue
   Z=R.normal(size=(k,k))+1j*R.normal(size=(k,k));Z=(Z+Z.conj().T)/2;Z-=np.trace(Z)/k*np.eye(k);Z=Z/(1+np.linalg.norm(Z,2));V=la.expm(1j*Z/N)@np.diag(np.exp(1j*old));v=cent[j]+np.angle(np.linalg.eigvals(np.exp(-1j*cent[j])*V));out.extend(v);ranks.append((k,max(v)-min(v)))
   ck(np.max(np.abs(np.sort(v)-np.sort(old)))<=1/N+1e-12,'true_bounded_per_label')
  for d in [1.01e-5,3e-5,1e-4]:
   loss=count(theta,d/N)-count(out,d/N);lower=sum(k-1 for k,diam in ranks if diam>2e-4/N);ck(loss>=lower,'all_unordered_pairs_inc_cross')
  # Different initial components cannot merge; wrong unbounded translations can do that.
  bad=[(t-cent[j]) for j,k in enumerate(sizes) for t in (theta[sum(sizes[:j]):sum(sizes[:j+1])])]
  ck(count(bad,1.01e-5/N)>count(theta,1.01e-5/N),'unbounded_cross_block_negative')
for k in [3,5,8,15]:
 for j in range(50):
  X=R.normal(size=(k,k));G=X@X.T;S=np.diag(R.uniform(.5,1,k));nu=np.linalg.eigvalsh(S@G@S);mu=np.linalg.eigvalsh(G);ck(min(nu-mu/4)>-1e-10,'noncommuting_covariance_minmax')
print(json.dumps({'counts':dict(C),'scope':'independent full unmarked pair comparisons and exact finite native arithmetic; stress matrices are not literal eigenvectors at inaccessible levels'},indent=2))
