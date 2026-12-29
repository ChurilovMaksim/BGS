#!/usr/bin/env python3
"""Independent Decimal physical barrier, sine tails and finite rank mask stress."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
import random, math
import numpy as np
getcontext().prec=60
def need(p,msg):
 if not p:raise RuntimeError(msg)
def native(n,den):
 N=41**n;T=5*N//41;e=D(1)/den;s=D(N)*D('1e-80');gamma=D('.9')
 W=(1/e+2*(1+D(T).ln())/(1-e))/3
 beta=s*s*D(N)*D('1.325')*W*W/(2*gamma*gamma)
 lost=D(40)/41*sum(min(beta,D(41)**(-j)) for j in range(n))+D(1)/N
 dis=D('3.61')*(D(41)**D('-2.5')+2*lost.sqrt())+2*D(41)/5*e
 needs=(D('1.151')*s)**3*D(T)/(3*e)
 need(needs<1-gamma and D('1.151')*s<.5,'Cayley guard fails')
 return dis
def sine():
 pi=D('3.141592653589793238462643383279502884197');R=D(1024);H=D(41)**5/5
 v=(8*(1-D(2).ln())/3).sqrt()/(2*pi**3);b=(1+4/pi)*v**(D(1)/3)*R**(-D(2)/3)
 p=(D('.5')+b)**2+2*b+2*(8*R/(pi*(H-4*R))).sqrt()
 need(p<D('.290'),'sine bound failed')
 return p
def random_mask():
 rng=np.random.default_rng(413);ct=0
 grid=(np.arange(100000)+.314)*2*np.pi/100000
 for n in (2,3,7,9):
  for _ in range(5):
   x=rng.random(n)*2*np.pi;d=rng.uniform(-.06,.06,n);y=x+d
   m=lambda w:abs((1/np.tan((grid[:,None]-w[None,:])/2)).mean(axis=1))<1
   ax,ay=m(x),m(y);need(np.count_nonzero(ax!=ay)/len(ax)<sum(abs(d))/np.pi+4*n/len(ax),'mask transport failed')
   need(abs(np.mean(ax)-.5)<2*n/len(ax),'fairness error');ct+=1
 return ct
if __name__=='__main__':
 vals31=[native(i,640) for i in range(5,32)];vals30=[native(i,10000) for i in range(5,31)]
 need(max(vals31)<D('.065') and max(vals30)<D('.005'),'native probabilities fail')
 print(f'PASS all {len(vals31)+len(vals30)} physical barrier runs; max native mask disagreements {max(vals31):.9f}, {max(vals30):.9f}; centered Sine two-bit upper {sine():.9f}; {random_mask()} random finite spectra transport/fairness stress checks.')
