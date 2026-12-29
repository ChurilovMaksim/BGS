if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
from scipy.linalg import schur
from fractions import Fraction
import math,json
rng=np.random.default_rng(202612291)
unitarity=involution=derivative=trace=profiles=balance=0
worst=0.;worst_profile=0.
for N in (3,7,17,29,53):
 for z in (.5,1.25,2.,4.):
  c=N+z;k=c*c-N*N
  t=np.linspace(-N/2,N/2,1201)
  zet=np.exp(2j*np.pi*t/N)
  r=1/(N*zet-c)
  C=(k*r+c)/N
  assert np.max(abs(abs(C)-1))<2e-13
  assert np.max(abs((c*C-N)/(N*C-c)-zet))<2e-12
  unitarity+=len(t);involution+=len(t)
  h=1e-6
  zp=np.exp(2j*np.pi*(t+h)/N);zm=np.exp(2j*np.pi*(t-h)/N)
  diff=((c*zp-N)/(N*zp-c)-(c*zm-N)/(N*zm-c))/(2*h)
  assert np.max(abs(abs(diff)-2*np.pi*k/N*abs(r)**2))<2e-7
  derivative+=len(t)
  A=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
  H=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));H=(H+H.conj().T)/2
  hval,V=np.linalg.eigh(H);B=(V*np.exp(1j*.01*hval/max(abs(hval))))@V.conj().T@A
  eps=np.linalg.svd(B-A,compute_uv=False).sum()
  DA,VA=schur(A,output='complex');DB,VB=schur(B,output='complex')
  aa=np.diag(DA);bb=np.diag(DB);vals=[]
  for x in np.arange(256)/256:
   arr=aa*np.exp(-2j*np.pi*x);brr=bb*np.exp(-2j*np.pi*x)
   C1=(VA*((c*arr-N)/(N*arr-c)))@VA.conj().T
   C2=(VB*((c*brr-N)/(N*brr-c)))@VB.conj().T
   vals.append(np.linalg.svd(C2-C1,compute_uv=False).sum())
  ratio=np.mean(vals)/eps;worst=max(worst,ratio);assert ratio<1.005
  trace+=1
# Exact stable scaling exponents by rational arithmetic
for q in range(1,300):
 e=Fraction(1,q*q*q*q*q*q)
 eta_s=Fraction(1,q*q*q);eta_l=Fraction(1,q*q*q*q)
 assert eta_s*eta_s==e and eta_l**3==e**2
 assert e/eta_s==eta_s and e/Fraction(1,q*q)==eta_l
 balance+=1
# Uniform circular inverse chart and smooth profile Fourier weighted sums;
# mollified interval via analytic logistic-style compact polynomial ramp.
for N in (101,401,1601):
 z=1.;c=N+z
 y=np.arange(65536)/65536
 Z=np.exp(2j*np.pi*y);zet=(c*Z-N)/(N*Z-c)
 t=N*np.angle(zet)/(2*np.pi)
 for eta in (.25,.125,.0625,.03125):
  x=np.clip((1+eta-abs(t))/(2*eta),0,1)
  g=x**4*(35-84*x+70*x*x-20*x**3) # C^3 compact transition
  coeff=np.fft.fft(g)/len(g)
  m=np.fft.fftfreq(len(g))*len(g)
  scaled=eta*np.sum(abs(m)*abs(coeff))
  assert scaled<30
  worst_profile=max(worst_profile,scaled);profiles+=1
print(json.dumps(dict(status='PASS finite controls only',scalar_unitary_mobius=unitarity,mobius_involution=involution,derivative_modulus=derivative,integrated_unitary_trace_contraction=trace,smoothed_profile_fourier=profiles,exact_balance=balance,max_integrated_trace_ratio=worst,max_scaled_profile_fourier=worst_profile),indent=2))
