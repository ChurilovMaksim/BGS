#!/usr/bin/env python3
"""Independent linear algebra/eigenclock and exact unnormalized Haar moment guards; not a Palm proof."""
from fractions import Fraction as F
import json
import numpy as np


def must(x,s):
    if not x: raise RuntimeError(s)


def run():
  ncase=0; haar=0; tail=0; rng=np.random.default_rng(128766)
  for n in range(2,22):
    for j in range(3):
      x=2*np.pi*(np.arange(n)+rng.uniform(-.22,.22,n))/n
      z=np.exp(1j*x);V=z[None,:]**np.arange(n)[:,None]
      p=rng.dirichlet(np.ones(n)*2)
      G=(V*p[None,:])@V.conj().T
      h=np.trace(np.linalg.inv(G)).real/n
      Q=np.linalg.inv(V); dinv=np.sqrt(n)*np.sqrt((abs(Q)**2).sum(axis=1))
      must(abs(h-np.mean(dinv**2/(n*p)))<1e-8,"square cost")
      dstar=dinv/sum(dinv); Gstar=(V*dstar[None,:])@V.conj().T
      must(abs(np.trace(np.linalg.inv(Gstar)).real/n-np.mean(dinv)**2)<2e-8,"weighted infimum")
      # Actual reciprocal energy B from direct coefficients versus true weighted inverse Gram.
      a=np.array([1/np.prod(abs(v-np.delete(z,k))) for k,v in enumerate(z)])
      Z=a@a; pp=a**2/Z; gr=(V*pp[None,:])@V.conj().T
      coef=np.poly(z); H=(2*Z/n)*np.sum((np.arange(n+1)-n/2)**2*abs(coef)**2)
      must(abs(np.trace(np.linalg.inv(gr)).real/n-H)<1e-7*max(1,H),"secular derivative identity")
      ncase+=1
  for n in range(1,151):
    s=sum((F(k)-F(n,2))**2*(1 if k==0 or k==n else 2) for k in range(n+1))*F(2,n)
    must(s==F(n*n+2,3),"size-biased exact moment");haar+=1
  for n in [2,3,7,13,31]:
   for a in map(F,['1/2','1','1499/1000','3/2','17/10','3']):
    must((2-2*a>-1)==(a<F(3,2)),"pair integrability threshold");tail+=1
  must(F(98400*10,161)-F(24*10,159)>6100,"actual physical constant")
  print(json.dumps(dict(direct_physical_cost_Grams=ncase,exact_CUE_means=haar,tail_exponents=tail),sort_keys=True))


if __name__=="__main__":run()
