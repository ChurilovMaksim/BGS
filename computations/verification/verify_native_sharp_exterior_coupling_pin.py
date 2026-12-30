#!/usr/bin/env python3
"""Sharp blind-interval TV, wave transfer, and full first-tower remote positive reads. Finite controls only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
import math,json
import numpy as np
import scipy.linalg as la
from scipy.special import i1,j1
from numpy.polynomial.legendre import leggauss
C=Counter();pi=math.pi;xs,ws=leggauss(90)
# Independent Bessel density for both finite wave Picard sums, including endpoint atoms, verifies entire transforms.
for R in (.23,.93,2.1):
 for T in (.41,1.3,2.7):
  t=T*xs;y=np.sqrt(T*T-t*t)
  for sign,ff in ((1,i1),(-1,j1)):
   den=sign*R*T/2*ff(R*y)/y
   if sign==1:assert min(den)>0
   for z in (0.,.61,R,2.3,-1.7,.37j,1j*R):
    g=np.cos(T*z)+T*sum(ws*den*np.cos(t*z));ref=np.cos(T*np.sqrt(complex(z*z-sign*R*R)))
    assert abs(g-ref)<4e-11;C['analytic_wave_plus_minus_independent_density']+=1
# Exact rational Picard majorant induction after integration of (v-t)t^(2j) and cutoff shielding example.
for n in range(45):
 for p in (F(1,7),F(4,3),F(5,2)):
  x=p**(2*n+2)*F(1,math.factorial(2*n))*(F(1,2*n+1)-F(1,2*n+2))
  assert x==p**(2*n+2)/math.factorial(2*n+2); C['exact_Picard_time_integrals']+=1
J=36000;j=np.arange(1,J+1); wrong=[]
for B in (.76,1.6,2.3):
 for R in (.2,.71,1.25,2.05):
  u=B*R;s=math.sinh(u); nodes=np.sqrt(R*R+(j*pi/B)**2);a=2*u*s*(-1.)**j/(u*u+(pi*j)**2);a0=s/u; tail=2*u*s/(pi*pi*J)
  assert abs(a0+sum(abs(a))-math.cosh(u)) < tail+2e-12
  assert a0+sum(abs(a))<=math.cosh(u)+1e-12 and sum(a[a<0])<0
  for omega in B*np.array([-1.,-.993,-.59,-.001,0.,.272,1.]):
   v=a0*np.cos(omega*R)+a@np.cos(omega*nodes);assert abs(v-1)<tail+2e-12;C['all_band_exterior_Fourier_readings_including_edges']+=1
  # Every sample lies on the dual extremal absolute envelope; diagonal test away from its grid must be strictly smaller.
  for n in range(16):
   z=np.hypot(R,n*pi/B);pred=np.cos(B*np.sqrt(max(0,z*z-R*R)))/math.cosh(u)
   assert abs(pred-(-1)**n/math.cosh(u))<3e-14
   zn=np.hypot(R,(n+.37)*pi/B);assert abs(np.cos(B*np.sqrt(zn*zn-R*R)))<.9
   C['strict_exterior_alternating_equality_set']+=2
  bad=a0*np.cos(B*R)+a@np.cos(B*(R+j*pi/B));wrong.append(abs(bad-1))
assert max(wrong)>.5
# Signed complex finite dual integrals and Hahn variation lower bound (rational, within finite sampling of dual).
for t in range(2,30):
 for e in range(1,8):
  b=F(t,11)+1;eps=F(e,11);pos=F(t+e,3);neg=F(2*t,9);v1=F(1,b);v2=-F(1,b)
  signed=pos*v1-neg*v2;TV=pos+neg
  assert b*signed==TV and (signed<1-eps or TV>=b*(1-eps));C['exact_finite_dual_variation_calculations']+=1
# Complete coherent physical energy (N=41, physical generator has both diagonal and off-diagonal modes).
n=41;i=np.arange(n);x=i[:,None];y=i[None,:];z=np.exp(2j*pi*i/n); M=z[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/np.sqrt(n); A=np.zeros_like(M)
def env(j):return (1-np.real(z[7*j%n]))*(1+np.real(z[j%n]))
A[i,i]=np.real(z[(7*i)%n])+env(i)*(.1+np.imag(z[i])/100)-.1
A[i,(i+1)%n]=(-3-4j)/1000*env(i+pow(2,-1,n));A[(i+1)%n,i]=np.conj(A[i,(i+1)%n]);av,Q=la.eigh(A);U=Q.conj().T@M@Q
ms=np.arange((5*n+3)//4,7*n//4+1);w=16*np.maximum(0,1-4*np.abs(ms/n-1.5))**2;budget=sum(w);B=1.75*(max(av)-min(av))+.01
V0=float(F(60072000,2825761));
def vf(h):
 # Trace-power identity avoids amplification of rounded eigenvalues by large powers.
 V=np.exp(1j*h*av/n)[:,None]*U
 P=np.linalg.matrix_power(V,int(ms[0])); traces=[]
 prev=int(ms[0])
 for m in ms:
  for _ in range(prev,int(m)):P=P@V
  traces.append(np.trace(P)/n);prev=int(m)
 return float(w@abs(np.array(traces))**2)
assert abs(vf(0)-V0)<2e-12
leg,weights=leggauss(9);out=[]
for R in (.27,.75):
 for ell in (6,12,22):
  d=.015;r=.9;T=B+r;H=2*ell/r; kmax=int(T*H/pi)+1; vals=[0.,0.];mass=[0.,0.]; minabs=1e6
  for lg,wt in zip(leg,weights/2):
   Rp=R+(1+lg)*d/2;u=Rp*T;s=np.sinh(u)
   for k in range(kmax+1):
    h=np.hypot(Rp,k*pi/T)
    if h>H:continue
    co=(s/u if not k else 2*(-1)**k*u*s/(u*u+(pi*k)**2));damp=np.sinc(r*h/(ell*pi))**ell;v=(vf(h)+vf(-h))/2
    idx=k%2;mass[idx]+=wt*abs(co)*damp;vals[idx]+=wt*abs(co)*damp*v;minabs=min(minabs,h)
  Z=mass[0]-mass[1];answer=(vals[0]-vals[1])/Z;tv=sum(mass)/Z;bound=np.cosh(T*(R+d))*2**(-ell)
  assert minabs>R and min(mass)>.01 and abs(Z-1)<bound+1e-12 and abs(answer-V0)<2*budget*bound/Z+2e-11
  assert tv>=np.cosh(B*R)-2*bound*np.cosh(B*R)/Z-1e-12 and tv<=np.cosh(T*(R+d))/Z+2e-12
  out.append([R,ell,format(tv,'.8g'),format(vals[0]/mass[0],'.9g'),format(vals[1]/mass[1],'.9g'),format(answer,'.10g')]);C['literal_N41_strictly_exterior_two_mean_reconstructions']+=1
print(json.dumps(dict(counts=C,N41_reference=format(V0,'.12g'),N41_cases=out,scope='Actual generator and bare N=41 spectral benchmark; replacing M by the literal 1e-80 kick shifts every complete real read by at most 2*sum(w*m)*N*1e-80*norm(A). No limit of measured means or physical BGS claim.'),sort_keys=True,indent=2))
