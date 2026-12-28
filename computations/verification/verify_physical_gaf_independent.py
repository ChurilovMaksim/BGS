#!/usr/bin/env python3
"""Independent exact Laurent square-energy and Gaussian analytic normalization checks."""
import math
import cmath
import json
from fractions import Fraction as F


def must(x,s):
    if not x: raise RuntimeError(s)


def conv(a,b):
    d={}
    for i,ai in a.items():
        for j,bj in b.items():d[i+j]=d.get(i+j,(F(0),F(0)))
    for i,(ar,ax) in a.items():
     for j,(br,bx) in b.items():
        rr,xx=d[i+j];d[i+j]=(rr+ar*br-ax*bx,xx+ar*bx+ax*br)
    return {i:v for i,v in d.items() if v!=(0,0)}


def comb(*ae):
    d={}
    for a,e in ae:
      for i,(ar,ax) in a.items():
         r,y=d.get(i,(F(0),F(0)));d[i]=(r+e*ar,y+e*ax)
    return {i:v for i,v in d.items() if v!=(0,0)}


def sqnorm(a):return sum(r*r+x*x for r,x in a.values())


def run():
  one={0:(F(1),F(0))};cos=lambda k: {i:(F(1,2),F(0)) for i in [k,-k]}
  sin={1:(F(0),F(-1,2)),-1:(F(0),F(1,2))}
  r=conv(comb((one,1),(cos(7),-1)),comb((one,1),(cos(1),1)))
  g0=comb((cos(7),1),(r,F(1,10)),(conv(r,sin),F(1,100)),(one,F(-1,10)))
  energy=sqnorm(g0)+sqnorm(r)/20000
  must(energy==F(66033,160000),"exact phase-averaged trigonometric square")
  damp={(k,0) for k in g0}|{(k,p) for k in r for p in [-1,1]};trans={(3*k-2*p,-4*k+3*p) for k,p in damp}
  must(len(damp)==len(trans)==32,"support count")
  must(all(x and y for x,y in trans) and max(max(abs(x),abs(y)) for x,y in trans)==36,"exact no incoming diagonal on either primitive axis")
  ap=float(energy)/2;checks=0
  for z in [0,.5,-.4j,.6+.81j,-.7+.3j]:
   for w in [0,1.3,-1.2j,.45-.3j]:
    cov=sum((2*ap*z*w.conjugate())**k/math.factorial(k) for k in range(60))*cmath.exp(-ap*z*z-ap*w.conjugate()**2)
    must(abs(cov-cmath.exp(-ap*(z-w.conjugate())**2))<4e-15,"sesquianalytic kernel")
    checks+=1
  print(json.dumps(dict(centered_actual_Fourier_energy=str(energy),half_variance=str(energy/2),
                        exact_original_and_transport_support=len(damp),Gaussian_complex_pairs=checks),sort_keys=True))


if __name__=="__main__":run()
