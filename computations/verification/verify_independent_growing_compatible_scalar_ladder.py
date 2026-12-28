"""Finite conditional mixing, same-trace powers, and size-bias monotonicity checks."""
if not __debug__:raise RuntimeError('Verification requires standard Python, not optimized mode.')
from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
import numpy as np
C=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def mat(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
P=[[F(3,4),F(1,4)],[F(1,2),F(1,2)]];pi=[F(2,3),F(1,3)]
def block(w):return pi[w[0]]*np.prod([P[i][j] for i,j in zip(w,w[1:])],dtype=object)
for h in (1,2,3):
  B=list(product(range(2),repeat=h))
  for g in (0,1,2,3,5,8):
    K=P
    for _ in range(g):K=mat(K,P)
    ratio=max(K[i][j]/pi[j] for i,j in product(range(2),repeat=2))
    ck(ratio==1+2*F(1,4)**(g+1),'fixed_law_uniform_relative_tail_precision')
    for E in (B,B[:1],B[1::2]):
      for G in (B,B[-1:],B[::2]):
        joint=sum(block(w)*K[w[-1]][z[0]]*block(z)/pi[z[0]] for w,z in product(E,G))
        ck(joint<=ratio*sum(map(block,E))*sum(map(block,G)),'arbitrary_block_events_relative_not_absolute')
    if h==2:
      for r in (1,2,3):
        # selected non-product diagonal joint event, not cartesian block subset
        for perm in (False,True):
          val=0;ref=0
          for ws in product(B,repeat=r):
            zs=tuple(w[::-1] for w in ws) if perm else ws
            x=np.prod([block(w)*K[w[-1]][z[0]]*block(z)/pi[z[0]] for w,z in zip(ws,zs)],dtype=object)
            y=np.prod([block(w)*block(z) for w,z in zip(ws,zs)],dtype=object)
            val+=x;ref+=y
          ck(val<=ratio**r*ref,'r_law_joint_column_event')
for n in (7,9,13):
 x=np.arange(n);H=np.exp(2j*np.pi*x[:,None]*x[None,:]/n)
 mu=np.arange(1,n+1,dtype=float);mu/=mu.sum()
 f=np.exp(2j*np.pi*x**2/(2*n+1))*(.8+.2*np.cos(2*np.pi*x/n))
 y=H@(mu*f);hat=H@mu;z=hat[1];rmu=np.zeros(n);rmu[0]=1;rb=rmu.copy().astype(complex)
 for r in range(1,13):
  rmu=np.array([sum(rmu[(i-x)%n]*mu) for i in x]);rb=np.array([sum(rb[(i-x)%n]*mu*f) for i in x])
  ck(np.max(abs(H@rmu-hat**r))<1e-13,'true_convolution_harmonic_identity')
  ck(np.max(abs(H@rb-y**r))<1e-13 and np.all(abs(rb)<=rmu+1e-14),'same_trace_rth_power_bounded_sum_map_density')
  ck(abs((H@rmu)[1]-z**r)<1e-13 and abs(z**r)>0,'nonhaar_witness_not_product_normalization')
  for l in range(n):
    v=np.roll(f*np.exp(2j*np.pi*l*x/n),0)
    # Perturb all original entries by the same controlled unit scalar: power
    # loss is at most r times single error, not an independence assumption.
    a=H@(mu*v);q=a*np.exp(.011j);ck(np.max(abs(q**r-a**r))<=r*np.max(abs(q-a))+1e-13,'uniform_lipschitz_on_unit_disk')
 # Integer and real incl nonuniform immutable spectrum, conditioning X≥v.
 X=abs(y)**2
 for s in (.05,.5,1.3,2.4,4.7,7.99):
  r=int(np.ceil(s));a=X**s;b=X**r
  ck(sum(X*a)/sum(a)<=sum(X*b)/sum(b)+1e-14,'ceil_size_tilt_monotone_moment_ratio')
  for u in X:ck(sum(a[X>=u])/sum(a)<=sum(b[X>=u])/sum(b)+1e-14,'ceil_size_tilt_monotone_tail')
ck(F(9,10)**40<F(1,30),'nonzero_character_witness_not_uniform_under_large_convolution')
print(json.dumps({'scope':'Finite rank-independent conditional transfer and literal algebra of a same-scalar lift, not a growing-order asymptotic test','checks':C},sort_keys=True,indent=2))
