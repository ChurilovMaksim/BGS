#!/usr/bin/env python3
"""Independent exact combinatorial checks of relative [2^q,5] negative class."""
from fractions import Fraction as F
from math import comb,factorial,log,lgamma
from itertools import permutations
import json

def check(x):
    if not x:raise RuntimeError('failed')
def conv(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
      for j,y in enumerate(b):z[i+j]+=x*y
    return z

def chars(q):
    num=[1]
    for _ in range(q):num=conv(num,[1,0,-1])
    num=conv(num,[1,0,0,0,0,1]); out=[]
    for j in range(len(num)-1):out.append(num[j]-(out[j-1] if j else 0))
    check(conv(out,[1,1])==num);return out

def sumchi(q):
    k=2*q+5;return sum(F(x,comb(k-1,r)) for r,x in enumerate(chars(q)))

def poly_power(a,n):
    out=[1]
    for _ in range(n):out=conv(out,a)
    return out

def beta(q):
    k=2*q+5; P=poly_power([1,-2],q); Q=poly_power([1,-1],5);Q[5]+=1
    Z=conv(P,Q);return k*sum(F(x,j+1) for j,x in enumerate(Z))

exact=0; brute=[]; signcases=0; growth=0
for q in range(0,82,2):
    k=2*q+5;S=sumchi(q);check(S==beta(q));check(F(k,16*(q+1))<=S<=F(k,q+1));exact+=1
    # Infer count for fixed k-cycle and relative type.
    count=F(factorial(k-1),2**q*factorial(q)*5)*S;check(count.denominator==1 and count>0)
    if q in (0,2):
      n=k;sig=tuple((j+1)%n for j in range(n)); inv=[sig.index(j) for j in range(n)]; count_direct=0
      for seq in permutations(range(1,n)):
        seq=(0,)+seq; tau=[None]*n
        for i,j in zip(seq,seq[1:]+seq[:1]):tau[i]=j
        pi=[inv[tau[j]] for j in range(n)];seen=set();lens=[]
        for i in range(n):
            if i in seen:continue
            j=i;ell=0
            while j not in seen:seen.add(j);ell+=1;j=pi[j]
            lens.append(ell)
        if sorted(lens)==[2]*q+[5]:count_direct+=1
      check(count_direct==count);brute.append(dict(k=n,count=count_direct))
    for p in (F(1,10),F(1,5),F(1,16)):
        z2= -p*p; z5= -p**5;check(z2**q*z5<0);signcases+=1
# Stirling selected q near x at t0. Compare log term normalized by x.
for p in (.03,.1,.25):
 for D in (10000,50000,150000):
    t0=4/3;x=t0*t0*p*p*D/2;q=2*int(x/2)
    if q<2:continue
    val=q*log(x)-lgamma(q+1)
    check(val>=q/2);growth+=1
print(json.dumps(dict(status='PASS',exact_hook_Beta_cases=exact,brute_fixed_cycle_counts=brute,negative_sign_cases=signcases,selected_Stirling_growth=growth),sort_keys=True))
