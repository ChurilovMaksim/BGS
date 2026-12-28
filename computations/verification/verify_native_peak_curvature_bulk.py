#!/usr/bin/env python3
"""Independent rational series, explicit repeated finite spectra and sharpness checks."""
import math
import cmath
import random
import json
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq


def must(ok,label):
    if not ok: raise RuntimeError(label)


def run():
  R=random.Random(741313); rec=0; et=0
  for L in [1,2,3,7,10,19,30,44]:
    for k in range(10):
      delta=F(1,100*L)
      x=[F(0)]+[delta*F(R.randint(-8,8),8) for j in range(L)]
      y=[F(0)]
      for j in range(1,L+1):
        vv=-x[j]-2*sum(x[h]*y[j-h] for h in range(1,j));y.append(vv)
        must(abs(y[j]+x[j])<=delta*((1+2*delta)**(j-1)-1),"uniform prefix error coefficient")
        rec+=1
      z=[F(0)]
      for j in range(1,L+1): z.append(-y[j]-2*sum(y[h]*z[j-h] for h in range(1,j)))
      must(x==z,"exact antipodal involution")
    for j in range(1,L+1):
      # exact composition saturation for sequences with signs chosen to agree
      must(sum((2*delta)**(k-1)*delta*math.comb(j-1,k-1) for k in range(2,j+1))==delta*((1+2*delta)**(j-1)-1),"composition sum")
      et+=1
  num=0; peaks=0
  for d,r in [(2,5),(3,7),(4,9),(5,11),(3,41)]:
    # Construct a sector with d-1 physical roots extremely close to one another and the last too
    # inside a tiny sector subarc, giving one dominant within-sector gap-peak shape.
    x0=np.linspace(.0005,.0085,d)
    x=np.sort(np.concatenate([(x0+2*np.pi*k)/r for k in range(r)]))
    n=d*r
    means=np.array([np.mean(np.exp(1j*m*x)) for m in range(1,r)])
    must(np.max(abs(means))<1e-13,"vanishing subperiod traces")
    ys=[]
    for j in range(n):
      a,b=x[j],(x[j+1] if j<n-1 else x[0]+2*np.pi)
      ys.append(brentq(lambda t: float(np.mean(1/np.tan((t-x)/2))),a+1e-13,b-1e-13,xtol=1e-15,rtol=1e-15))
    y=np.array(ys);q=1/np.mean(1/np.sin((y[None,:]-x[:,None])/2)**2,axis=0)
    must(abs(sum(q)-1)<1e-11,"true peak normalization")
    must(np.max(np.abs(q-np.roll(q,d)))<1e-13 and np.max(q)>.99/r,"near sharp atom for exactly zero modes")
    H=-sum(q*np.log(q))
    must(abs(H-math.log(r))<.01,"near sharp entropy")
    for j in range(1,r):
      # Both weighted-family measure and seed are checked in their actual angular coordinates.
      u=np.sum(q*np.exp(1j*j*y)); must(abs(u)<2e-12,"weighted arc modes");num+=1
    peaks+=n
  print(json.dumps(dict(rational_prefix_coefficients=rec,composition_caps=et,verified_root_and_peak_modes=num,
                        actual_replicated_gap_peak_weights=peaks),sort_keys=True))


if __name__=="__main__":run()
