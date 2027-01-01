#!/usr/bin/env python3
"""Independent matrix-coordinate and exact thermodynamic controls (not a numerical proof of uniform asymptotics)."""
if not __debug__: raise RuntimeError('No optimized execution')
import math, json, cmath
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
R=np.random.default_rng(413126)
def req(x,s):
 if not x: raise ArithmeticError(s)
def un(n):
 C=R.normal(size=(n,n))+1j*R.normal(size=(n,n));q,r=np.linalg.qr(C);return q*np.diag(r)/np.abs(np.diag(r))
def basis(n):
 out=[]
 for j in range(n):
  a=np.zeros((n,n),complex);a[j,j]=1j/math.sqrt(n);out.append(a)
 for j in range(n):
  for k in range(j+1,n):
   a=np.zeros((n,n),complex);a[j,k]=1/math.sqrt(2*n);a[k,j]=-a[j,k];out.append(a)
   a=np.zeros((n,n),complex);a[j,k]=a[k,j]=1j/math.sqrt(2*n);out.append(a)
 return np.array(out)
nbr=ndrift=nenergy=noff=0;worst=0.
for n in (3,5,9):
 U=un(n);m=min(6,n);K=np.arange(1,m+1);b=basis(n)
 for t in (.11,.7,1.23):
  sig=np.array([np.trace(np.linalg.matrix_power(U,j)) for j in K])*np.exp(-K*t/2);d=np.conj(sig)/K;E=np.sum(abs(sig)**2/K)
  x=un(n);h=R.normal(size=(n,n))+1j*R.normal(size=(n,n));h=(h+h.conj().T)/2
  totaloff=0.;ma=0
  for v in np.arange(32)*t/32:
   y=expm(1j*v*h)@x;Y=np.array([np.linalg.matrix_power(y,int(k)) for k in K]);w=np.exp(-K*(t-v)/2);p=np.trace(Y,axis1=1,axis2=2);Z=p*w;ma=max(ma,np.max(abs(Z)))
   D=K[:,None]*w[:,None]*np.einsum('iab,gba->ig',Y,b);Gram=D@D.conj().T;Pseudo=D@D.T
   for i,j in enumerate(K):
    for l,k in enumerate(K):
     if j>=k:
      z2=j*j*math.exp(-j*(t-v)) if j==k else j*k/n*math.exp(-k*(t-v))*Z[j-k-1]
      er=abs(Gram[i,l]-z2);worst=max(worst,er)
      req(er<6e-13,'true conjugate radial Gram with difference harmonic')
      if j>k:
       req(abs(Pseudo[i,l]+j*k/n*math.exp(-(j+k)*(t-v)/2)*np.trace(np.linalg.matrix_power(y,int(j+k))))<6e-13,'forbidden sum-harmonic decouples only for complex variance')
       noff+=1
      nbr+=1
   # Direct cutoff Girsanov covariance via a deterministic path of honest U(n) matrices (not declared a heat sample).
   off=Gram-np.diag(np.diag(Gram));totaloff+=abs(np.real(d@off@np.conj(d)))*t/32
   for j in K:
    lhs=abs(j/(2*n)*sum(Z[k-1]*Z[j-k-1] for k in range(1,j)));rhs=(j*(j-1)/(2*n))*max(abs(Z))**2
    req(lhs<=rhs+4e-15,'pointwise nonlinear drift prefix bound');ndrift+=1
  req(totaloff<=ma*m*(1+math.log(m))*E/n+1e-10,'integrated absolute matched-test bracket on one path')
  # Fourier energy as actual all-pair logarithmic interaction. Avoid use of Fock model.
  z=np.linalg.eigvals(U);z=z/abs(z);q=math.exp(-t)
  es=-np.sum(np.log(abs(1-q*z[:,None]*z.conj()[None,:])))
  J=max(110,int(90/t));jh=np.arange(1,J+1);p=np.sum(z[:,None]**jh,axis=0);ed=np.dot(np.exp(-jh*t)/jh,abs(p)**2)
  req(abs(es-ed)<2e-11,'untruncated damped energy vs literal pair log kernel');nenergy+=1
# Genuine macroscopic lower moments forcing cancellation of a nonminimal harmonic under true heat.
ncancel=0;maxrel=0
for t in (.4,1.2,2.1):
 a=.13;B=t*a*a
 for n in (21,61,181):
  # F(theta) mass density [1+2a cosθ+2B cos2θ] positive, deterministic midpoint quantiles.
  z=np.array([cmath.exp(1j*brentq(lambda th:th+2*a*math.sin(th)+B*math.sin(2*th)-2*math.pi*(j+.5)/n,0,2*math.pi)) for j in range(n)])
  p1=np.sum(z);p2=np.sum(z*z);s0=math.exp(-t)*(p2*math.cosh(t/n)-p1*p1*math.sinh(t/n));s1=math.exp(-t/2)*p1
  req(abs(s0/n)<.00015 and abs(s1/n)>.035 and abs(p2/n)> .006,'second macroscopic mode cancels after heat but first survives')
  maxrel=max(maxrel,float(abs(s0/n)));ncancel+=1
# Envelope splitting in the true bounded-E hypothesis with j factor; stress the sharper sqrt(log) intermediate split.
ncaps=0
for a in (1.11,1.33,1.92,2.3):
 for logn in (15,33,60,95):
  n=math.exp(logn);J=logn/math.log(a);j=np.arange(1,math.ceil(6*J)+60)
  # Put all energy on each one of the most dangerous available harmonics, then at sparse two-split mixtures.
  for z0 in (int(J/2),int(J-math.log(logn)/(2*math.log(a))),int(J),int(J+2)):
   for M in (.5,3.8):
    q=np.zeros_like(j,dtype=float);i=z0-1;q[i]=min(n*n,M*z0*math.exp(2*z0*math.log(a)))
    bas=np.sum(np.exp(-2*j*math.log(a))*q/j);m0=np.sum(np.exp(-j*math.log(a))*q/j);tilt=np.sum(np.exp((-2*math.log(a)+2/logn)*j)*q/j)
    req(bas<=M*(1+1e-12) and m0<=6*(1+M)*n/math.sqrt(logn) and tilt<=M*math.exp(4/math.log(a))*(1+1e-6),'bounded energy is not a fixed pointwise pressure prefactor')
    ncaps+=1
print(json.dumps(dict(status='PASS; independent finite budget and countercontrols',true_group_diagonal_and_conjugate_brackets=nbr,distinct_true_nonconjugate_sum_modes=noff,pointwise_split_drift_observations=ndrift,direct_pair_log_Hardy_energies=nenergy,integrated_matched_noise_budgets=9,macro_second_mode_cancellation=ncancel,max_cancelled_normalized_mean=maxrel,energy_cap_tilt_controls=ncaps,largest_raw_matrix_gram_error=worst),indent=2))
