#!/usr/bin/env python3
"""Directed true action interpolation for bounded relation search; writes only integer vectors."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import isqrt
import mpmath as mp,json,sys,os
from pathlib import Path
W=Path(__file__).parent

def directed(raw,B,J):
 assert 20*7**(J+1)*10**B<10**(76*(J+1)),'phys normalized Cauchy tail below unit of chosen fixed scale'
 P=B+40;D=10**P;out=10**B
 def lo(a,b):return a//b
 def hi(a,b):return -((-a)//b)
 def add(a,b):return (a[0]+b[0],a[1]+b[1])
 def scale(a,n):return (n*a[0],n*a[1]) if n>=0 else (n*a[1],n*a[0])
 def div(a,n):return (lo(a[0],n),hi(a[1],n))
 def prod(a,b):
  x=[u*v for u in a for v in b];return (lo(min(x),D),hi(max(x),D))
 def poly(c,I):
  a=(0,0)
  for x in reversed(c[:-1]):a=add(prod(a,I),(x*D,x*D))
  return div(a,c[-1])
 def atan(q):
  s=(0,0);k=0;z=q
  while True:
   den=(2*k+1)*z;t=(lo(D,den),hi(D,den));
   if den>D:
    # Kahan alternating remainder is bracketed by this next term and zero.
    return add(s,(0,t[1]) if k%2==0 else (-t[1],0))
   s=add(s,scale(t,1 if k%2==0 else -1));k+=1;z*=q*q
 Pi=add(scale(atan(5),16),scale(atan(239),-4));s=div(scale(Pi,2),10**80)
 sq=isqrt(2*D*D);X2=(sq,sq+1)
 mp.mp.dps=P+30;u=int(mp.floor(2*mp.cos(mp.pi/14)*D));p=lambda a:a**6-7*a**4*D**2+14*a*a*D**4-7*D**6;assert p(u)<0<p(u+1);X3=(u,u+1)
 def action(C,I):
  y=(0,0)
  for j in range(len(C)-1,-1,-1):y=add(prod(y,s),div(poly(C[j],I),j+1))
  tail=Q(20)*(Q(7,10**76)**(J+1));bl=hi(tail.numerator*D,tail.denominator);y=add(y,(-bl,bl));return y
 J2=raw['second'];A2=[action([r[i] for r in J2],X2) for i in range(1,9)];A3=[action(r['jets'],X3) for r in raw['third']];Z=(D//10,D//10);forms=dict(joint=[Z]+A2+A3,third_relative=[add(a,scale(Z,33)) for a in A3],third_absolute=[scale(Z,3)]+A3)
 result={}
 for k,X in forms.items():
  A=[];width=0
  for l,h in X:
   q=l//(D//out);bound=max(abs(l-q*(D//out)),abs(h-q*(D//out)));assert bound<2*(D//out);width=max(width,Q(bound,D//out));A.append(str(q))
  result[k]=dict(rows=A,rounding_error_strict_bound=2,max_verified_error=str(width))
 return dict(decimal_digits=B,series_highest_derivative_coefficient=J,physical_tau='1e-80',sources='positive root polynomial certificate, true Machin alternating interval, exact real-field closed Hamilton phase jets, analytic disk absolute remainder',vectors=result)
