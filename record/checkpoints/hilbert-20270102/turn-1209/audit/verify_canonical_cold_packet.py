#!/usr/bin/env python3
"""True discrete projection integrals, signed logdet, bare matrix and rational tower witnesses."""
import json,sys,math,itertools as it, fractions, hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from collections import Counter
if not __debug__: raise RuntimeError("refusing optimized validation")
F=fractions.Fraction
counts=Counter(); info={}
def check(k, ok):
 if not ok: raise ArithmeticError(k)
 counts[k]+=1
def test(A): return np.minimum(np.abs(A)**4,256)
def tent(t):return np.maximum(0,4-16*np.abs(t-1.5))
def q(r):return max(F(0),F(4)-16*abs(r-F(3,2)))
# Direct integral of a cyclic Toeplitz determinant using the exact uniform
# quadrature grid (larger than the highest single angular Fourier mode).
rng=np.random.default_rng(991372)
for n in (1,2,3,4):
 L=29; xx=np.arange(L); roots=np.exp(2j*np.pi*xx/L); configs=np.array(list(it.combinations(range(L),n)));w=roots[configs]
 det=np.ones(len(w))
 for i,j in it.combinations(range(n),2):det*=abs(w[:,i]-w[:,j])**2
 det/=L**n;check('direct_dpp_normalization',abs(sum(det)-1)<1e-10)
 for b in (n,n+2,n+4):
  freq=np.arange(b,b+n//2+1); traces=(w[:,:,None]**freq).sum(axis=1)/n
  for r in range(5):
   a=rng.integers(-5,6,len(freq))+1j*rng.integers(-5,6,len(freq))
   if not np.any(a):a[0]=1
   z=traces@a; m2=np.dot(det,abs(z)**2); c4=np.dot(det,abs(z)**4)-2*m2**2
   ac=np.correlate(a,a,'full')/n;hh=np.arange(-(len(freq)-1),len(freq))
   pred=np.sum(abs(ac)**2*(1-2*np.maximum(0,1-abs(hh)/n)))/n
   check('direct_dpp_mean2',abs(det@z)<2e-10 and abs(det@(z*z))<2e-10 and abs(m2-np.vdot(a,a).real/n)<2e-9)
   check('direct_dpp_fourth',abs(c4-pred)<1e-8*(1+abs(pred)) and pred<0)
# Direct all ordered nonempty labelled partitions for mixed 4-point
# cumulants; integer lattice trace is computed by literal site walks.
ordered=[]
for l in range(1,5):
 for f in it.product(range(l),repeat=4):
  if len(set(f))==l: ordered.append((l,f))
def path(n,s):
 if sum(s):return 0
 c=0
 for a in range(n):
  v=a
  for h in s:
   v+=h
   if v<0 or v>=n:break
  else:c+=1
 return c
def literal(n,freq):
 out=F(0)
 for l,f in ordered:
  s=[0]*l
  for a,h in zip(f,freq):s[a]+=h
  out+=F((-1)**(l+1)*path(n,s),l)
 return out
for n in range(1,11):
 for a,b,c in it.product(range(n,n+4),repeat=3):
  for d in {a+c-b,n+2}:
   if d<n:continue
   exp=n-max(0,n-abs(a-b))-max(0,n-abs(a-d)) if a+c==b+d else 0
   check('exact_ordered_logdet_site_walk',literal(n,(a,-b,c,-d))==exp)
# Exact convolution and integral by polynomial multiplication.
u=[F(2,3),0,-1,F(1,2)];v=[F(4,3),-2,1,F(-1,6)]
def polyint(x,a,b,p=0):
 return sum(i*j*F(b**(k+l+p+1)-a**(k+l+p+1),k+l+p+1) for k,i in enumerate(x) for l,j in enumerate(x))
i0=2*(polyint(u,0,1)+polyint(v,1,2));i1=2*(polyint(u,0,1,1)+polyint(v,1,2,1))
check('rational_spline_integrals',(i0,i1)==(F(151,315),F(103,630)))
k4=-4*i0+2*i1; m4=2*F(8,3)**2+k4
check('exact_sine_moments',(k4,m4)==(F(-167,105),F(3979,315)))
info['sine_fourth']=str(m4);info['target_cumulant']=str(k4)
for n in (8,16,24,32,64,100,200,400,800,1600):
 a=np.array([q(F(m,n)) for m in range(5*n//4,7*n//4+1)],float);co=np.correlate(a,a,'full')/n
 hh=np.arange(1-len(a),len(a))
 v4=np.sum(abs(co)**2*(1-2*(1-abs(hh)/n)))/n
 check('finite_to_sine_riemann',v4<0 and abs(v4-float(k4))<170/n**2)
# If bandwidth hypothesis is removed, a wide high-frequency band can
# genuinely produce the opposite sign (also stable after smooth cutoff).
for n in range(6,60):
 a=np.ones(5*n+1)/n; hh=np.arange(-5*n,5*n+1);co=np.correlate(a,a,'full')*n
 check('adverse_wide_band_positive',np.sum(co**2*(1-2*np.maximum(0,1-abs(hh)/n)))/n>35)
hs=np.arange(11,15);a=F(41,5);wts=[q(h/a) for h in map(int,hs)]
check('integer_four_tooth_weights',wts==[F(k,41) for k in (60,140,108,28)])
for m in range(1,100):
 yy=(m/99-.5)*.2
 z=8/float(a)*(np.exp(-2j*np.pi*hs*yy)@np.asarray(wts,float))
 check('peak_all_four_modes',abs(z)>4)
low=F(256,5)-F(1024,41)-256*14*F(22,7)*a/10000
check('literal_strict_room',low>16 and m4<13 and F(167,105)-F(896,1800)>1)
info['literal_uniform_lower_with_rational_pi']=str(low)
# Full true compressed bare kernel at N=41 and the genuine physical kick
# at resolvable couplings (literal perturbation is separately bounded by
# analytic transport, not rounded floating-point matrix differences).
n=41; x=np.arange(n); theta=2*np.pi*x/n;M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))%n)/n)/np.sqrt(n)
A=np.zeros((n,n),complex); co=lambda h,z: np.cos(2*np.pi*h*z/n)
r=lambda z: (1-co(7,z))*(1+co(1,z))
for i in x:
 A[i,i]=co(7,i)+r(i)/10+r(i)*np.sin(2*np.pi*i/n)/100-.1
 j=(i+1)%n;val=(-3-4j)/5*r((i+pow(2,-1,n))%n)/200; A[i,j]=val;A[j,i]=val.conjugate()
check('true_native_operators',np.linalg.norm(M.conj().T@M-np.eye(n))<1e-13 and np.linalg.norm(A,2)<1.6)
phase=np.arange(8192)/8192; f=np.arange(5*n//4,7*n//4+2)
vals=[]
for s in (0.,1e-4,2e-4,1e-3,.003,.01):
 U=expm(1j*s*A)@M;u=np.linalg.eigvals(U)
 tr=(u[:,None]**f).sum(axis=0)/n
 z=np.exp(-2j*np.pi*np.outer(phase,f))@(tr*tent(f/n))
 for delta in np.arange(8)*128:
  ii=(np.arange(0,len(z),8)+delta)%len(z)
  check('native_quadrature_stability',abs(test(z).mean()-test(z[ii]).mean())<.05)
 check('actual_cold_pinned_packet',test(z).mean()>26 and abs(abs(z).dot(abs(z))/len(z)-sum(abs(tr*tent(f/n))**2))<1e-10)
 vals.append(round(test(z).mean(),8))
info['true_matrix_U41_grid_bounded_means']=vals
# Clock tower plus singleton, no Monte Carlo. For levels 1,2 the whole
# original unshifted packet is accumulated by an exact DFT coefficient law.
for n in (1,2):
 N=41**n;L=2**16; freqs=np.arange(5*N//4,7*N//4+2);tr=np.ones(len(freqs))
 for j in range(1,n+1):
  T=5*41**(j-1);tr+=(8*T)*(freqs%T==0)
 coeff=np.zeros(L,complex);coeff[freqs]=tr/N*tent(freqs/N)
 z=np.fft.fft(coeff);check('complete_bare_origin_quadrature',test(z).mean()>26 and np.mean(abs(z)**2)>20)
 info['bare_mean_n'+str(n)]=round(float(test(z).mean()),9)
# Confirm one-cut budgets directly across small model cyclic Fourier modes.
for t in range(5,150):
 for l in {1,max(1,t//7),max(1,t//3)}:
  j=np.arange(1,t);d=np.minimum(j,t-j);ss=np.sum(1/abs(1-np.exp(2j*np.pi*j[d>l]/t))**2)/t
  check('cyclic_cut_weight_operator',ss<=t/(8*l)+1e-12)
# tau=N^-5/3 divided by slowly increasing factor; false cut L=1 can
# lose a growing power, unrestricted negative asymptotic not certified.
for n in (2,4,8,12,16,20,24,32,40,60,80,100):
 N=41.**n;T=5*N/41;s=T**(-2/3)/math.log(T);L=max(1,math.ceil(s*T))
 bound=s*math.sqrt(T*L)+s*s*T*math.sqrt(T/L)+s*s*T
 comp=s*math.sqrt(T)+2*s**1.5*T+s*s*T
 check('optimized_one_cut',bound<=2*comp and L<T/2)
print(json.dumps(dict(checks=dict(counts),total=sum(counts.values()),evidence=info),indent=2,sort_keys=True))
