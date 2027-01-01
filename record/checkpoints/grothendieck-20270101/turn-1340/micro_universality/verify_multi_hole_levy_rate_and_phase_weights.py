#!/usr/bin/env python3
import json, math, random
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad
if not __debug__: raise SystemExit('FAIL: optimized Python disables assertions')
rng=random.Random(3107+518)
def residues(H,E):
 return {v:F(math.prod(v-h for h in H),math.prod(v-e for e in E if e!=v)) for v in E}
def dist(N,A):
 # Confluent Weyl Laurent coefficients: only finitely many through max highest weight.
 out={};mx=max(A)-N+1
 for w in range(min(A),mx+1):
  val=F(0)
  for a in A:
   if a<=w:
    val+=F((-1)**(N-1)*math.factorial(N-1)*math.comb(N+w-a-2,w-a),math.prod(a-b for b in A if b!=a))
  out[w]=val
 assert sum(out.values())==1 and all(v>=0 for v in out.values())
 return out
def rate(N,H,E):
 res=residues(H,E); assert sum(res.values())==0
 value=-2*sum(v for e,v in res.items() if e<0)/N # E|W|
 return value
cases=probs=phase_cases=quad_cases=0; mx_quad=mx_ratio=0.; min_rate=100.;max_rate=0.
for N in (3,4,5,7,9,13,17):
 for r in range(2,min(N,6)+1):
  for trial in range(10):
   while True:
    H=sorted(rng.sample(range(N),r)); p=rng.randint(1,r-1)
    E=rng.sample(range(-3*N,0),p)+rng.sample(range(N,4*N),r-p-1)
    last=sum(H)-sum(E)
    if last>=N and last not in E:E=sorted(E+[last]);break
   A=sorted((set(range(N))-set(H))|set(E)); assert len(A)==N and sum(A)==sum(range(N));pW=dist(N,A)
   true=sum(abs(k)*v for k,v in pW.items());pred=rate(N,H,E);assert true==pred and sum(k*v for k,v in pW.items())==0 and pred>0;cases+=1;probs+=len(pW)
   c=(N-1)/2;hh=(np.array(H)-c)/N;ee=(np.array(E)-c)/N
   def integrand(t):
    R=np.prod((1j*t-hh)/(1j*t-ee));return 1-R.real
   I=4*quad(integrand,0,np.inf,epsabs=1e-10,epsrel=1e-10,limit=400)[0] # -J eigenvalue=2∫_R
   expected=2*np.pi*float(pred);err=abs(I-expected)/(1+expected);mx_quad=max(mx_quad,err);quad_cases+=1;assert err<2e-8
   min_rate=min(min_rate,expected);max_rate=max(max_rate,expected)
   if r==2:
    i=min(H);d=H[1]-H[0];M=E[1]-i;n=i-E[0];assert M-n==d
    D=-E[0];Ee=E[1]-N+1;C=F(n*M,M+n)
    for j in range(1,max(D,Ee)+2):
     for sign,depth in ((-1,D),(1,Ee)):
      q=F(0) if j>depth else C*F((N-1)*math.prod(range(depth-j+1,depth)),math.prod(range(depth+N-j-1,depth+N)))
      assert q==pW.get(sign*j,F(0)),(N,H,E,j,sign,q,pW.get(sign*j));phase_cases+=1
    assert sum(x for k,x in pW.items() if k<0)==C/(D+N-1)
    assert sum(x for k,x in pW.items() if k>0)==C/(Ee+N-1)
# Strict edge rate >0 but tends to0 with compact scaled near-edge exterior/hole collisions.
edge=[]
for N in (41,101,1001,10001):
 H=[0,1,N-2,N-1];E=[-2,-1,N,N+1];v=rate(N,H,E);assert v>0;edge.append({'N':N,'rate':2*np.pi*float(v)})
print(json.dumps({'exact_character_sector_cases':cases,'exact_weight_coefficients':probs,'exact_twohole_phase_weights':phase_cases,'positive_contour_replays':quad_cases,'max_scaled_contour_error':mx_quad,'min_positive_rate':min_rate,'max_rate':max_rate,'edge_controls_not_asymptotic_proof':edge,'result':'PASS'},sort_keys=True,indent=2))
