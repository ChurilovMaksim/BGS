"""Independent adversity: finite full circular Dyson kernels from polynomial synthetic division;
positive/nonunit density, spatial current, gauges, conditional-vacuum bookkeeping."""
import math,json
from collections import Counter
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
mp.mp.dps=66
rng=np.random.default_rng(202612304)
c=Counter();mx={};rows=[]
def ck(k,t):
 if not t: raise ArithmeticError(k)
 c[k]+=1
def peak(k,v):mx[k]=max(mx.get(k,0.),float(v))
def source(al,z):
 return sum((1+mp.exp(1j*(z-a)))/(1-mp.exp(1j*(z-a))) for a in al)/len(al)
def coeffs(al):
 # L_j(x)=z_j^L z^-L P(z)/((z-z_j)P'(z_j)).
 zs=[mp.exp(1j*a) for a in al];n=len(al);h=n//2
 P=[mp.mpf(1)]
 for z in zs:
  P=[-z*P[0]]+[P[k-1]-z*P[k] for k in range(1,len(P))]+[P[-1]]
 rows=[]
 for z in zs:
  q=[0]*n;q[-1]=1
  for k in range(n-1,0,-1):q[k-1]=P[k]+z*q[k]
  rem=abs(P[0]+z*q[0]);ck('exact-synthetic-division',rem<mp.mpf('1e-44'))
  prime=mp.polyval(q[::-1],z);rows.append([z**h/prime*b for b in q])
 return rows
def raw_points(n,phase,a,b,s):
 # Positive smooth nonuniform density, quantiles relative to one fixed origin.
 out=[]
 for j in range(n):
  t=2*np.pi*(j+s)/n
  y=brentq(lambda x:x+a*math.sin(x)+b/2*math.sin(2*x)-t,-.1,2*np.pi+.1,xtol=2e-15)
  out.append(mp.mpf(str(y+phase)))
 return out
def comb_kernel(cfs,al,t,k,N):
 # Distinct interpolation from source proof's horizontal/vertical saddle, no contour inputs.
 L=N//2
 qs=[2*mp.pi*u/N for u in (-.35,-.10,.18,.57)]
 xs=[k+u for u in qs]
 rs=[];gs=[]
 for x in xs:
  p=[mp.exp(1j*l*x+t*l*l/(2*N)) for l in range(-L,L+1)]
  rs.append([sum(row[i]*p[i] for i in range(N)) for row in cfs])
  gs.append([mp.sqrt(2*mp.pi*N/t)*sum(mp.exp(-N*(x-z+2*mp.pi*h)**2/(2*t)) for h in range(-3,4)) for z in al])
 K=np.array([[complex(sum(a*b for a,b in zip(r,g))/N) for g in gs] for r in rs])
 return K,np.asarray([float(u*N/(2*mp.pi)) for u in qs])
for N in (17,29,43,61):
 for a,b,phase in ((.51,.19,.25),(-.42,.09,.61)):
  al=raw_points(N,phase,a,b,.37);cfs=coeffs(al)
  for j,alj in enumerate(al):
   v=[mp.exp(1j*l*alj) for l in range(-N//2+1,N//2+1)]
   for i,cf in enumerate(cfs):
    ck('true-heat-forward-backward-all-cardinal-orthogonality',abs(sum(u*z for u,z in zip(cf,v))-(i==j))<mp.mpf('1e-39'))
  for th in [8.,13.]:
   t=mp.mpf(str(th))/N
   for origin in [phase+.11,phase+1.23,phase+2.72]:
    origin=mp.mpf(str(origin));d0=float(source(al,origin+1j*t).real);v=float(source(al,origin+1j*t).imag)
    K,x=comb_kernel(cfs,al,t,origin,N)
    dif=x[None,:]-x[:,None];G=K*np.exp(np.pi*v*dif);D=d0*np.sinc(d0*dif)
    peak('scaled-one-body-drifted-kernel-error',abs(G-D).max());peak('max-finite-drifting-current',abs(v))
    ck('true-heat-Hermitian-gauge-real-diagonal',np.max(abs(K.diagonal().imag))<3e-13 and np.min(K.diagonal().real)>0)
    for i in range(4):
     for j in range(i):
      si=np.ix_([i,j],[i,j]);K2=np.linalg.det(K[si]);G2=np.linalg.det(G[si]);D2=np.linalg.det(D[si])
      ck('abelian-real-gauge-visible-entries-cancels-in-DPP',abs(K2-G2)<5e-14)
      ck('actual-nontrivial-Brownian-pair-positivity',abs(K2.imag)<1e-12 and K2.real>0)
      err=abs(K2.real-D2);peak('finite-nonunit-sine-two-by-two-error',err)
      ck('finite-DPP-pair-vs-two-point-factor-expansion',abs(K2-(K[i,i]*K[j,j]-K[i,j]*K[j,i]))<2e-14)
     for j in range(4):
      if i!=j and abs(v)>.2 and abs(dif[i,j])>.25:
       # Failure of the naive kernel gauge (determinants themselves remain gauge-invariant).
       if abs(K[i,j]-D[i,j])>abs(G[i,j]-D[i,j])+.075:c['wrong-zero-drift-distinguished']+=1
    if abs(d0-1)>.25 and abs(K.diagonal().mean().real-d0) +.16 <abs(K.diagonal().mean().real-1):
     c['wrong-unit-density-distinguished']+=1
    rows.append([N,th,round(float(origin),4),round(d0,6),round(v,6),round(float(abs(G-D).max()),6)])
# Explicit periodic stationary local process, with genuine random phase and two invariant densities:
# normalized Cauchy convolution Fourier series; convergence at a moving shift not a pointwise mixing claim.
for d in (.31,.81,1.77,3.8):
 for width in (.37,1.2,2.4,9.,17.,31.):
  a=math.exp(-width*d);amp=2*d*a/(1-a)
  for slope in (-15.3,-1.7,-.31,0.,.77,23.):
   for j in range(16):
    x=rng.random()+slope*width;P=d*(1-a*a)/(1+a*a-2*a*np.cos(2*np.pi*x))
    ck('uniform-moving-shift-Cauchy-on-randomly-rooted-periodic-lattice',abs(P-d)<=amp+5e-12)
# Fixed-age equality of intensities is essential for decoupling vacuum.
for n in range(1,26):
 for k in range(n+1):
  w=k/(n+1); d=(n+1-k)/(2*n);rho=w*d
  ck('positive-component-saturates-Fatou-cap',abs(w*d-rho)<1e-15)
  if w<1 and rho<1-1e-10:
   extra=(1-rho)/2;ck('replacing-fixed-age-equality-by-at-most-one-is-insufficient',rho+extra<=1 and rho+extra>rho)
ck('finite-gauge-sign-seen',c['wrong-zero-drift-distinguished']>=30)
ck('density-distinguished',c['wrong-unit-density-distinguished']>=12)
print(json.dumps({'source':'4bf6f546f1bbd0592086d4d100e90bc79455750be0290eb7866737d7dab11641','controls':dict(c),'maxima':mx,'selected_first_last_cases':rows[:4]+rows[-4:],'scope':'independent synthetic-division finite arbitrary-start Dyson kernels, translation and vacuum adversaries; not an asymptotic proof or native density verification'},sort_keys=True,indent=2))
