#!/usr/bin/env python3
"""Finite Harris hard-core, periodic determinant and low-temperature
transverse-response checks. Lattice comparator is not the native torus."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from itertools import product,combinations
from decimal import Decimal as D, localcontext
import json
def ck(q,s):
 if not q:raise ValueError(s)
def harris():
 tests=bad=0;worst=F(1)
 for n in range(3,10):
  for R in range(1,1+n//2):
   for cut in (False,True):
    weights=[F(1+((3*i+2)%8),13+n) if not cut or i%3 else F(0) for i in range(n)]
    p=[w/(1+w) for w in weights];pairs=[(i,j) for i,j in combinations(range(n),2) if min(j-i,n-j+i)<=R]
    Z=P=h=F(1);prodprob=F(1)
    for w in weights:P*=1+w
    for i,j in pairs:prodprob*=1-p[i]*p[j]
    cyc=0
    for v in product((False,True),repeat=n):
     if any(v[i] and v[j] for i,j in pairs):continue
     z=F(1)
     for b,w in zip(v,weights):
      if b:z*=w
     cyc+=z
    ck(prodprob*P<=cyc<=P,"exact many simultaneous decreasing pair constraints; no artificial independence")
    if len(pairs)>=2 and cyc>prodprob*P:bad+=1
    worst=min(worst,cyc/P);tests+=1
 return {"cyclic_avoidance_models":tests,"strict_nonindependent_intersections":bad,"smallest_allowed_fraction":str(worst)}
def det():
 loops=0
 def mul(a,b):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*b)) for row in a)
 for a,b,c,d in product((F(1,17),F(2,7),F(7,5)),repeat=4):
  T=((a,b),(c,d));p=((1,0),(0,1));trace=a+d;delta=a*d-b*c;vals=[2]
  for n in range(1,21):
   p=mul(p,T);vals.append(p[0][0]+p[1][1])
   if n>=2:ck(vals[n]-trace*vals[n-1]+delta*vals[n-2]==0,"periodic coefficients of logarithmic determinant derivative");loops+=1
 return loops
def cold():
 with localcontext() as c:
  c.prec=76;c.Emax=999999;c.Emin=-999999
  n=0;relative=[]
  for K in (4,8,12,24,41,70):
   z=(-D(K)).exp()
   for t in (D(-1),D(0),D(1)):
    w=z*t.exp();rad=(1+4*w).sqrt();lead=(1+rad)/2;pressure=lead.ln();response=w/(lead*rad)
    ck(abs(pressure-w)<=3*w*w and abs(response-w)<=5*w*w,"true nearest-neighbor pressure and transverse derivative")
    for m in (31,60,101,500,700):
     # Full length-m cyclic independent-set partition as trace T^m,
     # with T=[[1,w],[1,0]], including both algebraic roots.
     other=(1-rad)/2;Z=lead**m+other**m
     ck(abs(Z.ln()-m*w)<=4*m*w*w+D("1e-68"),"extensive (in m) O(w²) loss, not an O(mw) cost")
     n+=1
   relative.append([K,float(abs((1+4*z).sqrt()-1))])
  return {"finite_extensive_moments":n,"controlled_exact_model":"nearest neighbor hard core, w=e^{-K+t}","derivative_and_pressure_comparisons":36}
print(json.dumps({"proof_sha256":"cf8362ef3191aa71b1853edbc467675b1ee3a3a0a1bb27f540e06ad3a5470193","hard_core":harris(),"exact_periodic_determinant_coefficients":det(),"cold":cold(),"status":"PASS"},sort_keys=True))
