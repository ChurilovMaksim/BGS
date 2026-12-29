#!/usr/bin/env python3
"""Determinant signs, dependent calendar collisions and genuine signed parent maps.
Small clock-limit/collision models; no assumption on a finite equidistribution rate.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as F
import numpy as np
sgn=raw=0
for n in range(3,68,2):
 ii=np.arange(n);xx=ii[:,None];yy=ii[None,:]; Fm=np.exp(2j*np.pi*((xx*yy)%n)/n)/np.sqrt(n); M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*xx*xx-2*xx*yy+3*yy*yy))%n)/n)/np.sqrt(n)
 expected=(1j)**((n*(n-1)//2+(n-1)**2)%4); assert abs(np.linalg.det(Fm)-expected)<1e-12 and abs(np.linalg.det(M)-expected)<1e-12; assert expected==(1j)**(-((n-1)//2)%4);sgn+=1
 b=pow(4,-1,n);inv2=pow(2,-1,n);assert b==inv2**2%n; assert (-3*pow(8,-1,n)*sum(i*i for i in range(n)))%n==0
 # Non-integer Fourier signs would change n=3/7 controls; the literal kernel is positive xy.
 raw+=int(expected.imag!=0)
for j in range(1,10):
 n=41**j;assert n%8==1 and ((n-1)*(2*n-1))%6==0 and (n*(n-1)//2+(n-1)**2)%4==0
assert sgn==33 and raw>0
# Exact proper-label projection for jointly dependent clocks (constant offsets retained) on a finite prime torus.
mod=7;theta=(1,3,3); assert sum(theta)%mod==0;proper=0
for omit in range(3):
 rows=Counter()
 for a,b in it.product(range(mod),repeat=2):
  z=(a,b,(-a-b)%mod);val=tuple((z[i],(z[i]+theta[i])%mod,(2*z[i])%mod,(-z[i])%mod) for i in range(3));assert all(sum(v[j] for v in val)%mod==0 for j in range(4));rows[tuple(val[i][0] for i in range(3) if i!=omit)]+=1
 assert len(rows)==mod**2 and set(rows.values())=={1};proper+=1
# Exact rank-two vs proportional nonconstant rows. Across labels, only q*theta near the chosen offsets can make the latter intersect.
ranktwo=shifted=forbidden=0
for mod in (11,17,31):
 for W1,W2 in (({0},{0}),({1,3},{0,1}),({mod-1,0},{2,3})):
  for i in range(mod):
   hits=sum(1 for x,y in it.product(range(mod),repeat=2) if (x+y+i)%mod in W1 and (2*x+3*y)%mod in W2);assert hits==len(W1)*len(W2);ranktwo+=1
  H=sum(int(x in W1 and (x+i)%mod in W2) for x,i in it.product(range(mod),repeat=2)); assert H==len(W1)*len(W2);shifted+=1
  goodi={i for i in range(mod) if any(x in W1 and (x+i)%mod in W2 for x in range(mod))};assert goodi=={(b-a)%mod for a,b in it.product(W1,W2)}
  # If one ignores the physical label offset, d and d+1 would become identical.
  forbidden+=int(W1==W2 and H!=mod*len(W1))
def turn(x):return x-math.floor(x+F(1,2))
def centers(k,o):return {((o+j)/k)%1 for j in range(abs(k))}
# Exact signed microlocal reparameterization on a sufficiently fine cyclic grid, including duplicate/negative clocks.
branch=shared=0
for ks,os in (((1,2),(F(0),F(0))),((2,-3),(F(1,3),F(1,2))),((-2,3),(F(0),F(0))),((1,1,-1),(F(1,4),F(1,4),F(1,2)))):
 n=53; C=[centers(k,o) for k,o in zip(ks,os)];allc=set().union(*C);shared+=sum(c in C[i] and c in C[j] for c in allc for i,j in it.combinations(range(len(ks)),2))
 for h in range(360*n):
  t=F(h,360*n); actual=[(j,n*turn(k*t-o)) for j,(k,o) in enumerate(zip(ks,os)) if -1<=n*turn(k*t-o)<2]
  predicted=[]
  for c in allc:
   u=n*turn(t-c)
   if abs(u)>2:continue
   for j,k in enumerate(ks):
    if c in C[j] and -1<=k*u<2:predicted.append((j,k*u))
  assert sorted(actual)==sorted(predicted);branch+=1
assert shared>0
# Test near-exceptional common origins, rather than incorrectly asserting finite-N zero probability of near branch alignment.
near=0
for k,l in ((1,2),(-2,3),(-1,1),(3,5),(2,-5)):
 for n in (71,113,179):
  M=211; close=0
  for h in range(M):
   o=F(h,M);gap=min(abs(turn(u-v)) for u in centers(k,o) for v in centers(l,o))
   if gap<=F(1,8*n):assert abs(turn((l-k)*o))<=F(abs(k*l),8*n);close+=1
  assert 0<close<=2*M*abs(k*l)/(8*n)+abs(l-k)+3; near+=M
# Exact limiting count covariance for W1=W2=[-1,1] at zero origin, clocks d and 2d.
I1=(F(-1),F(1));I2=(F(-1,2),F(1,2));joint_length=max(F(0),min(I1[1],I2[1])-max(I1[0],I2[0]));assert joint_length==1
print(json.dumps({'status':'PASS','bare_literal_DFT_kernel_determinants':sgn,'complex_sign_disambiguations':raw,'all_tower_determinant_identities':9,'dependent_proper_label_models':proper,'exact_rank_two_label_pair_hits':ranktwo,'equal_nonconstant_shifted_labels':shifted,'wrong_drop_constants_countermodels':forbidden,'exact_signed_cluster_preimage_windows':branch,'shared_parent_incidence':shared,'near_common_origin_constraints':near,'shared_zero_origin_count_covariance':int(joint_length)},sort_keys=True,indent=2))
