"""Exact empirical self-vector variance and Holder profile controls for the sparse-dictionary converse."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json
Z=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def ave(a):return sum(a,Q(0))/len(a)
for L in (2,3,4):
 rows=[(1,)+w for w in product((-1,1),repeat=L-1)]
 # g=<F,F(V)>/sqrt(L), x=F(V)/sqrt(L); multiply by sqrt(L) in all vector controls.
 centered=[tuple(sum(v)*r-1 for r in v)for v in rows]
 ck(all(sum(v[j]for v in centered)==0 for j in range(L)),'Walsh-true-exposing-profile-exact-mean')
 e0=ave([dot(y,y)for y in centered])
 v0=ave([(dot(y,y)-e0)**2 for y in centered])
 cov2=ave([dot(y,z)**2 for y,z in product(centered,repeat=2)])
 for M in (1,2,3,4):
    ns=[];pairres=[]
    for ii in product(range(len(rows)),repeat=M):
       s=tuple(Q(sum(centered[i][j]for i in ii),M)for j in range(L))
       rad=dot(s,s);ns.append(rad)
       for j,i in enumerate(ii):
          # Rminus removes gX_i/M from R exactly, not centered Z_i/M.
          xx=rows[i];mine=Q(L*sum(xx),M)
          left=tuple(s[k]-Q(sum(xx)*xx[k],M)for k in range(L))
          ck(dot(left,xx)+mine==dot(s,xx),'leave-one-out-self-term-exact')
    ck(ave(ns)==e0/M and ave([(r-e0/M)**2 for r in ns])==v0/M**3+Q(2*(M-1),M**3)*cov2,'exact-sample-centered-residual-fourth-variance')
# Pulse norming functions can be unbounded at finite p<2. Young deficit is still nonnegative
# and zero only at the dual exponent profile, no assumption of uniform L-infinity.
for p in (Q(3,2),Q(2),Q(3),Q(4)):
 q=p/(p-1)
 for w,z in product(range(-4,5),repeat=2):
    if w==0 and z==0:continue
    tight=(1 if w>=0 else -1)*abs(w)**float(q-1)
    diff=abs(z)**float(p)/float(p)+abs(w)**float(q)/float(q)-w*z
    ck(diff>=-1e-11 and (diff<1e-11)==(abs(z-tight)<1e-11),'dual-exposure-taut-only-on-actual-profile')
# On the sign branch discard a small |f| interval before removing the weight.
samples=[Q(v,12)for v in range(-12,13)]
for a in (Q(1,6),Q(1,4),Q(1,2)):
 for z in product((Q(-1),Q(0),Q(1)),repeat=3):
    zz=[z[i%3]for i in range(len(samples))]
    loss=ave([abs(w)*(1-(1 if w>=0 else -1)*t)for w,t in zip(samples,zz)])
    sq=ave([((1 if w>=0 else -1)-t)**2 for w,t in zip(samples,zz)])
    prob=Q(sum(abs(w)<=a for w in samples),len(samples))
    ck(sq<=2*loss/a+4*prob,'weighted-L1-sign-deficit-to-empirical-L2')
print(json.dumps(dict(sorted(Z.items())),indent=2))
