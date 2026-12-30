"""Finite contacts for the full marked secular realization; does not import author code."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("REFUSED: optimization disables exact controls")
from fractions import Fraction as Q
from collections import Counter
import math, json, cmath
import numpy as np

def plus(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[0],-x[1]
def times(x,y):return x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1]
def conjugate(x):return x[0],-x[1]
O=Q(0),Q(0)
def combine(X,Y):
    H=dict(X)
    for k,y in Y.items():H[k]=plus(H.get(k,O),y)
    return {k:x for k,x in H.items() if x!=O}
def prod(X,Y):
    h={}
    for k,x in X.items():
      for l,y in Y.items():h[k+l]=plus(h.get(k+l,O),times(x,y))
    return {k:x for k,x in h.items() if x!=O}
def reflect(X):return {-k:conjugate(x) for k,x in X.items()}

def solve():
    c=Counter(); bad=0
    # Fejer densities approaching (1-p) Haar + p delta_1. Use finite Fourier
    # convolution to compute g and its UNIQUE reconstructed analytic boundary;
    # normalize angular height by pi, and keep genuine complex pulse coefficients.
    for J in range(2,9):
     for p in (Q(1,7),Q(2,5),Q(5,6)):
      f={k:(p*(1-Q(abs(k),J+1)),Q(0)) for k in range(-J,J+1)};f[0]=Q(1),Q(0)
      base={0:(Q(0),Q(1)),**{h:(Q(0),2*f[h][0]) for h in range(1,J+1)}}
      for h in (1,2,4):
       w={0:(Q(1,2),Q(0)),h:(Q(2,15),Q(-1,15)),-h:(Q(2,15),Q(1,15))}
       wc=combine({0:(Q(1),Q(0))},{k:neg(x) for k,x in w.items()})
       for M in (1,J+h+4,2*(J+h)+9):
        a={M:(Q(1,13),Q(-1,20)),2*M:(Q(1,22),Q(1,24))}
        b={M:(Q(-1,17),Q(1,19)),3*M:(Q(1,23),Q(-1,28))}
        z=combine(base,prod(f,combine(prod(w,a),prod(wc,b))))
        im=prod({0:(Q(0),Q(-1,2))},combine(z,{k:neg(x) for k,x in reflect(z).items()}))
        reconstructed={0:times((0,1),im[0]),**{k:times((0,2),v) for k,v in im.items() if k>0}}
        if M==1:
         assert z!=reconstructed;bad+=1
        else:
         assert z==reconstructed and z[0]==(0,1) and set(k for k in z if k<0)==set()
         for k in range(0,M-(J+h)):
          assert im.get(k,O)==f.get(k,O);c['exact_preserved_macro_fourier_coefficients']+=1
         c['exact_singular_macro_fejer_analytic_arrays']+=1
    # Gap protection in the boundary r->0 map; exact squared comparison with
    # the Poisson weight 1/(1+t^2), even for arbitrarily chosen signed locations.
    for d in (Q(1,10),Q(1,3),Q(2,3),Q(1)):
      for m in (-13,-5,-2,-1,1,2,5,13):
       t=m*d
       for x in (-d/3,Q(0),d/8):
        for y in (d/11,d/8,d/4):
         assert x*x+y*y <= d*d/4
         assert ((t*t+1)/((t-x)**2+y*y))<=4*(1+1/(d*d))
         c['exact_zero_intensity_gap_dominators']+=1
    # A true circle pullback from a b-space array of 1-point/2-point motifs.
    # Uniform a-observers. Double roots are split by tiny opposite jitters.
    # At high n F_N converges to the appropriate pole resolvent (including
    # multiplicity and signed real Hilbert offset), not to one common lattice.
    def B(a,ep):return a+ep*np.sin(2*np.pi*a)/(2*np.pi)
    def inv(u,ep):
      lo=np.zeros_like(u);hi=np.ones_like(u)
      for _ in range(54):
       m=(lo+hi)/2
       small=B(m,ep)<u
       lo=np.where(small,m,lo);hi=np.where(small,hi,m)
      return (lo+hi)/2
    for ep in (.18,-.34,.51):
      for n in (256,1024,4096):
       u=(np.arange(n//2)+.5)/n;v=(np.arange(n//4)*2+1)/n+.5
       b=np.sort(np.r_[u,v+1/n**3,v-1/n**3]);aa=inv(b,ep)
       assert np.diff(aa).min()>0 and np.abs(B(aa,ep)-b).max()<2e-15
       c['simple_actual_pullback_labels']+=n
       roots=np.exp(2j*np.pi*aa)
       for center_b in (.1123,.2187,.3351,.6203,.7567,.8379):
        center=float(inv(np.array([center_b]),ep)[0]);rho=1+ep*math.cos(2*math.pi*center)
        d=-math.pi*ep*math.sin(2*math.pi*center)
        mult=1 if center_b<.5 else 2
        frac=(.5-n*center_b/mult)%1
        for z in (.12+.15j,-.19+.45j,.6j):
         w=cmath.exp(2j*math.pi*(center+z/n))
         true=1j*np.pi*np.mean((roots+w)/(roots-w))
         model=d+math.pi*rho/cmath.tan(math.pi*(frac-rho*z/mult))
         assert abs(true-model)<125/n,(n,ep,center_b,z,abs(true-model))
         c['actual_drift_and_multiplicity_field_comparisons']+=1
    c['inadequate_carrier_negative_controls']=bad
    return {'checks':dict(sorted(c.items())),'scope':'finite Fourier and actual-array interfaces only; no fixed-map claim or hosted approval','status':'PASS'}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
