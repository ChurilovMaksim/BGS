#!/usr/bin/env python3
"""Pure rational interval replay: no numerical sine, pi, sqrt, or precision-library assumptions."""
from fractions import Fraction as Q
from math import factorial,isqrt
import json
from replay_boundary_lacunary_response import gcoeff,seq,ck
D=10**62
def arctan(inv,k):
 s=sum(Q((-1)**j,(2*j+1)*inv**(2*j+1)) for j in range(k));r=Q(1,(2*k+1)*inv**(2*k+1));return (s-r,s+r)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):a=[r*s for r in x for s in y];return min(a),max(a)
def unit(x):return Q(x),Q(x)
def snap(x):return Q(x[0].numerator*D//x[0].denominator,D),Q(-((-x[1].numerator*D)//x[1].denominator),D)
def scale(a,x):return mul(unit(a),x)
def powi(x,j):
 ret=unit(1)
 for _ in range(j):ret=snap(mul(x,ret))
 return ret
def sinc_b(x):
 s=(x[0]+x[1])/2;h=(x[1]-x[0])/2;k=36
 t=sum((-1)**j*s**(2*j)/factorial(2*j+1) for j in range(k+1));e=s**(2*k+2)/factorial(2*k+3)+h/2;return snap((t-e,t+e))
def format_bounds(x,d=45):
 span=10**d
 a=x[0].numerator*span//x[0].denominator;v=x[1];b=-((-v.numerator*span)//v.denominator)
 def f(i):v=abs(i);return ('-' if i<0 else '')+str(v//span)+'.'+str(v%span).zfill(d)
 return [f(a),f(b)]
def main():
 p=snap(add(scale(16,arctan(5,60)),scale(-4,arctan(239,18))));lo=isqrt(2*D*D);s=snap((Q(lo,D),Q(lo+1,D)));ck(s[0]*s[0]<2<s[1]*s[1],'exact sqrt enclosure');w=snap(add(unit(3),scale(-2,s)));u=seq(20);out={}
 for a in (1,7,42,245,48510):
  z=unit(0)
  for j in range(1,len(u)):
   for (k,l),(x,y) in gcoeff().items():
    if l or a!=-k*u[j]:continue
    v=mul(p,powi(w,j));y0=scale(abs(k),v);z=add(z,mul(scale(x*x+y*y,powi(scale(8*a*k,v),2)),sinc_b(y0)))
  out[str(a)]=format_bounds(z)
  if a==1:ck(Q(4470965,10**8)<z[0] and z[1]<Q(4470966,10**8),'positive first harmonic');
  if a==7:ck(-1415<z[0]<=z[1]<-1414,'negative harmonic comparison')
  if a==245:ck(9577<z[0]<=z[1]<9578,'stronger positive literal TV witness')
 return dict(method='exact alternating Machin arctangents, integer-square-root rational brackets, integrated cosine Taylor-Lagrange sinc plus global Lipschitz 1/2',rational_K_intervals=out)
if __name__=='__main__':print(json.dumps(main(),indent=2))
