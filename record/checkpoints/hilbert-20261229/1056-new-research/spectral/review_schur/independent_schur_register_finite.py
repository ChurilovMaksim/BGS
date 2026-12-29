#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Assertions required')
import sympy as S
from itertools import permutations, combinations_with_replacement
import json
from math import comb
rec=0; leak=0;non=0;newton=0
for P,r,d in ((2,1,1),(3,1,2),(4,1,2),(3,2,2),(4,2,3),(5,1,3)):
 n=P*r+d;A=S.eye(r+d)
 for i in range(r+d-1):
  t=S.Rational(i+1,i+5);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t);G=S.eye(r+d);G[i,i]=G[i+1,i+1]=c;G[i,i+1]=s;G[i+1,i]=-s
  A=G*A
 D=S.eye(r+d);D[-1,-1]=S.I;A=D*A
 U=S.zeros(n);U[r:P*r,0:(P-1)*r]=S.eye((P-1)*r);ins=list(range((P-1)*r,n));outs=list(range(r))+list(range(P*r,n))
 for i,a in enumerate(outs):
  for j,b in enumerate(ins):U[a,b]=A[i,j]
 B=U[P*r:,P*r:];assert U*U.H==S.eye(n)
 non+=int(B*B.H!=B.H*B);T=S.eye(n);Bb=S.eye(d);eu=[S.Integer(1)];eb=[S.Integer(1)];tu=[0];tb=[0]
 for k in range(1,P+2):
  T=T*U;Bb=Bb*B
  if k<=P: assert T[P*r:,P*r:]==Bb;rec+=1
  if k==P+1:leak+=int(T[P*r:,P*r:]!=Bb)
  if k<P:
   assert T.trace()==Bb.trace();tu.append(T.trace());tb.append(Bb.trace())
   for e,t in ((eu,tu),(eb,tb)):e.append(S.cancel(sum((-1)**(h-1)*e[k-h]*t[h] for h in range(1,k+1))/k))
   assert eu[-1]==eb[-1] and (k<=d or eu[-1]==0);newton+=1
assert non>0 and leak>0
# Exact rational generic nearby P-cycle blocks, plus P-1 distinct singletons on the unit circle.
# Distinct class targets by distinct minute rational Cayley parameters. Enumerate coefficients directly.
cyc=0;sim=0
for P in range(2,7):
 for r in range(1,6):
  z=S.Symbol('z');root=lambda i: (10000+S.I*i)/(10000-S.I*i)
  # only nonzero full-polynomial coefficients, use two independent elementary-polynomial products rather than symbolic expansion
  def coeff(cs):
   a=[S.Integer(1)]
   for c in cs:
    a=[(a[k] if k<len(a) else 0)-c*(a[k-1] if k>0 else 0) for k in range(len(a)+1)]
    a=[S.cancel(v) for v in a]
   return a
  ca=coeff([root(i) for i in range(1,r+1)]);ss=[root(10+j) for j in range(1,P)]
  cb=coeff(ss);assert all(x!=0 for x in ca+cb)
  assert all(S.cancel(y**P-root(i))!=0 for y in ss for i in range(1,r+1));sim+=1
  for k in range(P*r+P): assert ca[k//P]*cb[k%P]!=0;cyc+=1
# Exact alternant exponent strictness and equal-weight dominance implies ordered leading rates.
sigs=adj=0
for n in range(2,7):
 a=[(n+2-i)**2 for i in range(n)]
 sig=[tuple(reversed(t)) for t in combinations_with_replacement(range(-2,3),n)]
 for v in sig:
  b=[v[k]+n-k-1 for k in range(n)];top=sum(x*y for x,y in zip(a,b));
  for i in range(n-1):assert (a[i]-a[i+1])*(b[i]-b[i+1])>0
  sigs+=1
 for v,w in zip(sig,sig[1:]):
  if sum(v)==sum(w) and any(sum(v[:j])!=sum(w[:j]) for j in range(1,n)):
   ps=[sum(v[:j])-sum(w[:j]) for j in range(1,n)]
   assert sum(a[k]*(v[k]-w[k]) for k in range(n))==sum((a[k]-a[k+1])*ps[k] for k in range(n-1));adj+=1
# Build genuinely nontrivial majorization by shifting 1 from an upper part to lower while preserving order.
for n in range(2,9):
 a=[(n+2-i)**2 for i in range(n)];v=[4*(n-i) for i in range(n)]
 for i in range(n):
  for j in range(i+1,n):
   w=v[:];w[i]-=1;w[j]+=1;assert sum(v)==sum(w) and all(sum(v[:k])>=sum(w[:k]) for k in range(1,n));
   assert sum(a[k]*(v[k]-w[k]) for k in range(n))>0;adj+=1
print(json.dumps(dict(genuine_residual_power_blocks=rec,first_Pplus1_return_can_differ=leak,nonnormal_residual_examples=non,exact_residual_newton_checks=newton,simple_sharp_secular_examples=sim,nonzero_sharp_coefficients=cyc,strict_integer_signature_scales=sigs,majorization_summation_tests=adj),sort_keys=True,indent=2))
