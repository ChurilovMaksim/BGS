"""Finite canonical normalization, hard adverse amplitude, exact cycle-index and marker controls."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial,prod
import numpy as np
import json
from verify_signed_rough_gram_and_diameter import rough_q_phi

def cycle_lens(p):
 seen=set();ls=[]
 for i in range(len(p)):
  if i not in seen:
   j=i;l=0
   while j not in seen:seen.add(j);l+=1;j=p[j]
   ls.append(l)
 return ls

def partitions(n,lo=1):
 if n==0:yield ()
 else:
  for i in range(lo,n+1):
   for tail in partitions(n-i,i):yield (i,)+tail

def main():
 canon=[];adverse=0;cycles=markers=aw=0;cycle_gen=0
 # 2π convention is essential: using q=.5 and omitting half-density sqrt(q) gives norm~sqrt(2).
 for K in (8,16,24,32,48,64,96):
  n=max(320,12*K);u=np.linspace(-1,1,n,endpoint=False)+1/n;s=u.copy();h=2/n;q,ph,_=rough_q_phi(u,s);gate=np.minimum(1.,np.maximum(0,(.96-abs(u))*15));g0=gate[:,None]*gate[None,:]
  T=np.sqrt(K)*h*np.sqrt(q)*g0*np.exp(2j*np.pi*K*ph);op=np.linalg.norm(T,ord=2)
  assert op<1.035;canon.append((K,float(op)))
  if K in (8,24,48,96):
   F0=np.sqrt(K)*h*np.exp(2j*np.pi*K*.5*np.outer(u,s));bad=np.linalg.norm(F0,ord=2);assert bad>1.3 and abs(bad/np.sqrt(2)-1)<1e-7;adverse+=1
 # Finite Gaussian anti-Wick positive contraction: exact Weyl packet identity at each d.
 rng=np.random.default_rng(411513)
 for n in (3,7,9,16,21):
  w=np.exp(-((np.arange(n)-(n-1)/2)**2)/(n/3));w=w/np.linalg.norm(w);I=np.eye(n);R=np.zeros((n,n),complex);A=R.copy()
  for x,p in product(range(n),repeat=2):
   v=np.roll(w,x)*np.exp(2j*np.pi*p*np.arange(n)/n);z=np.outer(v,v.conj())/n;R+=z;A+=rng.random()*z;aw+=1
  assert np.linalg.norm(R-I)<1e-12;assert min(np.linalg.eigvalsh(A))>=-1e-13 and max(np.linalg.eigvalsh(A))<=1+1e-13
 # Exact cycle-index recursion and direct permutation enumeration incl fixed point deletion, multiple weights.
 for mode in range(3):
  A=[F(0),F(0)]+[F((q+1)**(mode+1), (q+2)**(mode+3)) for q in range(2,9)];h=[F(1)]
  for k in range(1,9): h.append(sum((A[q]*h[k-q] for q in range(2,k+1)),F())/k)
  for k in range(1,9):
   val=F(0)
   for p in permutations(range(k)):
    ls=cycle_lens(p);val+=prod(A[q] for q in ls);cycles+=1
   assert val==factorial(k)*h[k];cycle_gen+=1
 # Any number of primitive cycles, any fixed T>1, total marker bound independent of number.
 for T,p in product((F(21,20),F(5,4),F(3,2),F(7,3)),range(1,22)):
  for ms in partitions(p):
   a=prod(T**m-1 for m in ms);b=T**p;assert 0<=a<=b;markers+=1
 print(json.dumps(dict(canonical_sharp_operator_scales=canon,wrong_half_density_adverse_scales=adverse,antiWick_finite_frame_vectors=aw,exact_permutation_terms=cycles,exact_cycle_generators=cycle_gen,exact_all_marker_partitions=markers),sort_keys=True))
if __name__=='__main__':main()
