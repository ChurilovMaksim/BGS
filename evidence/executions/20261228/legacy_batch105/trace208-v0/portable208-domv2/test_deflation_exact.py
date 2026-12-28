#!/usr/bin/env python3
"""Exact small-matrix adversarial checks of streamed H A-B H residual bound.
Finite tests complement, do not replace, proof of classical IEEE error estimate.
"""
if not __debug__:raise RuntimeError('optimized forbidden')
from fractions import Fraction as Q
import numpy as np
from redecide_dom import sqrt_interval
from flint import arb
import rest_dyadic as r
from dom_anchored import vecnorm

def cx(z):return Q.from_float(float(z.real)),Q.from_float(float(z.imag))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def sm(z,a):return z*a[0],z*a[1]
def dot(a,b):
 z=(Q(0),Q(0))
 for x,y in zip(a,b):z=add(z,mul(x,y))
 return z

def norm2(a):return sum(x[0]**2+x[1]**2 for x in a)

def main():
 rng=np.random.default_rng(208);guards=0
 for D in (5,9,16):
  for ex in (-20,0,20):
   A=(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))*2.**ex
   v=rng.normal(size=D)+1j*rng.normal(size=D);v/=np.linalg.norm(v);al=-v[0]/abs(v[0]);w=v.copy();w[0]-=al;tau=2./np.vdot(w,w).real
   u1=A@w;u2=w.conj()@A;beta=np.vdot(w,u1)
   B=A-tau*np.outer(w,u2)-tau*np.outer(u1,w.conj())+(tau*tau*beta)*np.outer(w,w.conj());Bw=B@w
   Efl=(A-tau*np.outer(w,u2))-(B-tau*np.outer(Bw,w.conj()))
   a=[[cx(x) for x in row] for row in A];b=[[cx(x) for x in row] for row in B];ww=[cx(x) for x in w];tt=Q.from_float(float(tau))
   h=[[sub((Q(int(i==j)),Q(0)),sm(tt,mul(ww[i],conj(ww[j])))) for j in range(D)] for i in range(D)]
   at=list(zip(*a));ht=list(zip(*h));diff=[]
   for i in range(D):
    for j in range(D):
     exact=sub(dot(h[i],at[j]),dot(b[i],ht[j]));diff.append(sub(exact,cx(Efl[i,j])));guards+=1
   _,nf=sqrt_interval(norm2(ww));_,fa=sqrt_interval(norm2([x for row in a for x in row]));_,fb=sqrt_interval(norm2([x for row in b for x in row]));_,u2f=sqrt_interval(norm2([cx(x) for x in u2]));_,bwf=sqrt_interval(norm2([cx(x) for x in Bw]));U=Q(1,2**53);C=Q(14142135623731,10**13);g=C*(2*D+2)*U/(1-(2*D+2)*U);tiny=Q(64*D*D,2**1022);scale=1+tt*nf
   err=(1+16*U)*tt*nf*g*(fa+fb)*nf+16*U*(fa+tt*nf*u2f+fb+tt*bwf*nf)+tiny*scale**2
   assert norm2(diff)<=err**2,(D,ex,float(norm2(diff)),float(err**2));guards+=1
   # exact rank-one reflector H²=I+tau(tau*n-2)ww^H
   n=norm2(ww)
   for i in range(D):
    for j in range(D):
     want=add((Q(int(i==j)),Q(0)),sm(tt*(tt*n-2),mul(ww[i],conj(ww[j]))))
     assert dot(h[i],ht[j])==want;guards+=1
 print('exact complex finite residual and reflector guards',guards)
if __name__=='__main__':main()
