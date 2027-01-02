"""Independent lower-annulus gate. Compact normalized chart tests; no native universal limit asserted."""
from collections import Counter
import cmath,hashlib,json,math,sys
from fractions import Fraction as F
import numpy as np
from scipy.special import roots_legendre
C=Counter(); M={}
def check(k,truth):
    if not truth: raise ValueError(k)
    C[k]+=1
def peak(k,v): M[k]=max(M.get(k,0.),float(abs(v)))
def grid(L,R,m):
    x,w=nodes[m];return (L+R+(R-L)*x)/2,(R-L)*w/2
def osc(x,nu):
    x=np.asarray(x);return np.abs(x)**.99*np.exp(1j*nu*np.log(np.maximum(1e-300,np.abs(x))))
def prim(x,nu): return x*osc(x,nu)/(1.99+1j*nu)
def density(u,s,r,eta):
    return 1+.55*u*s+2.7*(u*s)**2+eta*np.real(osc(u,2*np.pi/np.log(r))*osc(s,0))
def phi(a,b,l,r,eta):
    z=a*b;w=2*np.pi/np.log(r);c=1-1/r
    return c*z+.55*l*(1-r**(-2))*z**2/4+2.7*l*l*(1-r**(-3))*z**3/9+eta*np.real(prim(l*a,w)/l*(prim(b,0)-prim(b/r,0)))
def edge_slope(a,b,l,r,eta):
    w=2*np.pi/np.log(r)
    return (1-1/r)*a+.55*l*b*(1-r**(-2))*a**2/2+2.7*l**2*b**2*(1-r**(-3))*a**3/3+eta*np.real((prim(l*a,w)-prim(l*a/r,w))/l*osc(b,0))
nodes={m:roots_legendre(m) for m in (52,160,224)}
ks=(.25,1.,2.,9.,23.,46.)
ab=((.33,.95),(-1.08,-.43))
bb=((.38,.95),(-.98,-.36))
# Source-specific fidelity control: the historical FF polynomial was not the primitive of its RHO.
for a in [F(-13,10),F(4,5)]:
 for b in [F(-9,10),F(7,10)]:
  for l in [F(1,11),F(1,3)]:
   for r in [F(5),F(39,5)]:
    z=a*b; rem=(F(27,10)-F(11,20)**2)*l*l*(1-r**(-3))*z**3/9
    check('historical_FF_mismatch_is_nonzero',rem!=0)
witness=0
for r in (5.,7.8,31.):
 for l in (.027,.082,.29):
  for eta in (0.,.48):
   for a in (-1.08,-.43,.33,.95):
    for b in (-.98,-.36,.38,.95):
     w0,q0=grid(0.,1.,52); ws=l*a*w0**6;dws=6*a*w0**5*q0
     yy,yw=grid(b/r,b,52)
     true=np.sum(density(ws[:,None],yy[None,:],r,eta)*dws[:,None]*yw)
     res=abs(true-phi(a,b,l,r,eta));peak('primitive_error',res)
     check('independent_oriented_2d_integral',res<2e-13)
     ew,ewt=grid(a/r,a,52);total=sum(density(l*ew,b,r,eta)*ewt)
     de=abs(edge_slope(a,b,l,r,eta)-total)
     peak('endpoint_derivative_error',de);check('endpoint_derivative',de<9e-14)
     check('strict_oriented_edge',a*total>.68*(1-1/r)*a*a)
     check('period_discrete',abs(density(l*a,b/r,r,eta)-density(l*a/r,b,r,eta))<4e-15)
     if eta and abs(density(l*a*math.sqrt(r),b/math.sqrt(r),r,eta)-density(l*a,b,r,eta))>.001:witness+=1
   for A in ab:
    for B in bb:
     for K in ks:
      def calc(m):
       a,aw=grid(*A,m);b,bw=grid(*B,m);Z=a[:,None];Y=b[None,:]
       amp=np.sqrt(density(l*Z/r,Y,r,eta)*density(l*Z,Y,r,eta))
       out=np.exp(2j*np.pi*K*phi(Z,Y,l,r,eta))
       I=np.sum(amp*out*aw[:,None]*bw)
       bd=(np.exp(2j*np.pi*K*phi(A[1],b,l,r,eta))-np.exp(2j*np.pi*K*phi(A[0],b,l,r,eta)))/(2j*np.pi*K*b*(1-1/r))
       return I,sum(bw*bd)
      I,bd=calc(160);I2,bd2=calc(224)
      err=max(abs(I-I2),abs(bd-bd2));peak('two_resolution_error',err);check('two_resolution',err<9e-13)
      R=abs(I-bd)*(1+K)**.99/l**.99
      T=abs(bd)*(1+K)**1.99
      peak('scaled_hard_edge',T);peak('scaled_longitudinal_defect',R)
      check('both_nonsmoothed_edges',T<4)
      check('physical_amplitude_matched_to_phase',R<2)
check('countermodel_to_continuous_scaling',witness>40)
print(json.dumps({'checks':dict(sorted(C.items())),'total':sum(C.values()),'maxima':{k:float(f'{v:.9g}') for k,v in sorted(M.items())},'genuinely_logperiodic_witnesses':witness,'scope':'finite compact chart gates, polynomial plus non-polynomial discrete scaling density; not an asymptotic theorem or physical-kick simulation'},sort_keys=True,indent=2))

