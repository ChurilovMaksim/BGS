#!/usr/bin/env python3
"""Finite block permutation, sparse code, slot projection, and separate rate diagnostics."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import product,combinations,permutations
from math import prod,log,exp,ceil
from random import Random
import json,sys
r=Random(2953927)
def req(c,msg):
 if not c:raise AssertionError(msg)

def steps():
 b=within=large=0;worst=Q(0)
 for M in range(2,30):
  for rep in range(30):
   N=r.randint(M,12*M);counts=[0]*M
   if rep%3==0:counts[0]=N;large+=1
   else:
    for _ in range(N):counts[r.randrange(M)]+=1
   B=Q(N,M);a=[Q(v)-B for v in counts];D=max(map(abs,a));remain=list(range(M));s=Q(0);seq=[]
   while remain:
    pick=next((i for i in remain if s*a[i]<0),remain[0]);s+=a[pick];r0=abs(s);req(r0<=D,'signed block permutation prefix');worst=max(worst,r0/(D or 1));seq.append(pick);remain.remove(pick)
   req(s==0 and set(seq)==set(range(M)),'balance not exact');b+=1
   # Directly place every label including pathological jumps and compare its ordinal clock.
   xs=[i*B+B*Q(j+1,counts[h]+1) for i,h in enumerate(seq) for j in range(counts[h])];req(len(xs)==N and all(abs(x-j)<= D+B+max(counts)+1 for j,x in enumerate(xs)),'whole-array ordered clock deviation');within+=len(xs)
 return dict(balanced_circles=b,pathological_counts=large,actual_ordered_positions=within,max_prefix_over_bound=str(worst))

def vand(xs):
 if not xs:return 1
 q=len(xs);m=[[a**i for i in range(q)] for a in xs]
 # Bareiss elimination independent of the product formula.
 prev=1
 for k in range(q-1):
  p=m[k][k];req(p!=0,'unexpected zero pivot')
  for i in range(k+1,q):
   for j in range(k+1,q):m[i][j]=(p*m[i][j]-m[i][k]*m[k][j])//prev
  prev=p
 return m[-1][-1]

def torus():
 v=char=0
 for q in range(1,7):
  for xs in list(combinations(range(1,13),q))[:150]:
   d=vand(xs);req(d==prod(b-a for a,b in combinations(xs,2)) and d>0,'projection matrix rank');v+=1
   for rep in range(7):
    z=[r.randint(-3,3) for _ in xs];z[0]=1;req(any(sum(u*a**i for a,u in zip(xs,z)) for i in range(q)),'a nonzero Fourier charge projects to zero');char+=1
 return dict(integer_projection_minors=v,nonzero_pullback_characters=char)

def patches():
 vals=total=0
 for n in range(2,16):
  # Per-unit integer 120-tick cell, cluster support at 50..65 (width 1/8), window b=1/2.
  for rep in range(13):
   old=[r.sample(range(50,66),r.randint(0,5)) for _ in range(n)];new=[list(a) for a in old];j=r.randrange(n);new[j]=list(range(50,66));x=[120*i+a for i,row in enumerate(old) for a in row];y=[120*i+a for i,row in enumerate(new) for a in row];bad=0;L=120*n
   for t in range(L):
    a=sorted((z-t)%L for z in x if (z-t)%L<60);bb=sorted((z-t)%L for z in y if (z-t)%L<60);bad+=(a!=bb);total+=1
   req(bad<=75,'changing huge patch incorrectly charged outside support-window collar');vals+=1
 return dict(single_patch_arrays=vals,exact_common_origins=total)

def rate():
 c=0
 for G in [Q(1,2),1,2,4]:
  for logL in [20,30,50,80,150]:
   # Compute logs of code sizes without exponentiating N or the tiny angular widths.
   L=exp(logL);logH=2*logL/float(G);dcap=ceil(logH+1);h0=ceil(2*logL);cn=0.005/(1+2/float(G));lg1=h0*(cn*L/logL+3);lg2=dcap*(cn*L/logL+2+log(dcap)+dcap*logH);req(max(lg1,lg2)+logH<L/3,'template code exceeds available cell capacity');c+=1
 return c
if '--negative-control' in sys.argv:
 a=[-3,-3,-3,3,3,3];req(max(abs(sum(a[:j])) for j in range(len(a)+1))<=3,'false unchanged-order prefix control')
print(json.dumps(dict(status='PASS',scope='finite exact examples and size diagnostics only',**steps(),**torus(),**patches(),asymptotic_rate_diagnostics=rate()),sort_keys=True))
