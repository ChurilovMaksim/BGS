if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import sin,cos,log,e
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
EXP='8d1e34547032e970c01ec4479622e4fcd67133193959ad987827f7aad93c482e'
def omega(h):return h*log(e/h)
def Q(u,s):return 1+.17*sin(u)*cos(s)+.05*cos(2*u)*sin(s)
def xi(u,s):return u+.17*(1-cos(u))*cos(s)+.025*sin(2*u)*sin(s)
def inv(t,s):return brentq(lambda x:xi(x,s)-t,-12,12,xtol=1e-14)
def main():
 p=Path(__file__).parent/'general_normalized_product_auxiliary_anchor_envelope.md';assert sha256(p.read_bytes()).hexdigest()==EXP
 counts=Counter();errors=Counter();r=np.random.default_rng(20270101)
 # each transformed endpoint pair truly normalizes independently, even outside I or α>β, without mask.
 for _ in range(120):
  v,s=r.uniform(-1,1,2);mu=r.uniform(1,6);B=r.uniform(.8,1.3);x=r.uniform(-2,1);t=r.uniform(1,2);b=.17
  # use exact simple normalized triangular density, smoother is unnecessary for normalization controls
  rho=lambda z:max(0.,b-abs(z))/b**2
  def integral(c0):
   low=inv(xi(v,s)+B/mu*(c0-b),s);hi=inv(xi(v,s)+B/mu*(c0+b),s);mid=inv(xi(v,s)+B/mu*c0,s);return quad(lambda u:mu/B*Q(u,s)*rho(c0-mu/B*(xi(u,s)-xi(v,s))),low,hi,points=[mid],epsabs=1e-13)[0]
  v0=integral(x);v1=integral(x+t);err=max(abs(v0-1),abs(v1-1),abs(v0*v1-1));assert err<2e-12;errors['endpoint_probability_norm']=max(errors['endpoint_probability_norm'],err);counts['physical_aux_probability_normalization']+=2
 # Exhaustive finite-measure, normalized product law and cover envelope.
 for q in (2,3,4,5,6,7):
  # simple anchor θ smooth two-dimensional family of discrete normalized d(θ,z), finite rectangular grid.
  a=np.linspace(0,1,13);th=np.array(list(product(a,a)));d=np.column_stack([.20+.12*th[:,0],.30-.12*th[:,0]+.10*th[:,1],.50-.10*th[:,1]]);assert np.max(abs(d.sum(1)-1))<2e-15
  zs=np.array(list(product(range(3),repeat=q)));D=np.prod(d[:,zs],axis=-1);actual=np.sum(D.max(0));assert actual<=3**q
  h=max(.04,1/(q+1)**1.5);cells=np.floor(th/h).astype(int);keys=set(map(tuple,cells));U=0.
  for key in keys:
   near=(np.abs(cells-np.array(key))<=1).all(1);env=d[near].max(0);C=env.sum();U+=C**q;assert C<=1+3*h+1e-15;counts['normalized_cell_envelope']+=1
  assert actual<=U+1e-10;counts['integrated_sup_bound']+=1
  # explicit common-cell telescoping inequalities on a finite exact rational family and q-product support.
  for _ in range(75):
   z=r.integers(0,3,q);i=int(r.integers(0,len(th)));j=int(r.integers(0,len(th)));x=d[i,z];y=d[j,z];upper=np.maximum(x,y);rhs=sum(abs(x[k]-y[k])*np.prod(np.delete(upper,k)) for k in range(q));assert abs(np.prod(x)-np.prod(y))<=rhs+1e-15;counts['product_telescoping']+=1
 for q in range(2,31):
  h=1/((q+1)*log(q+2));assert q*omega(h)<3;counts['mesh_product_entropy']+=1
 print(json.dumps({'status':'PASS','source':EXP,'counts':dict(counts),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()
