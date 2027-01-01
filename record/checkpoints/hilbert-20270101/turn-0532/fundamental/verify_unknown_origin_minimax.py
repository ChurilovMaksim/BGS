"""Finite tests for the exact continuous-angle minimax/erasure window. No random-matrix surrogacy asserted."""
import math,json
import numpy as np
from scipy.special import ndtr,log_ndtr,logsumexp
from scipy.integrate import quad
from scipy.optimize import brentq
if not __debug__: raise RuntimeError('assertions required')
rng=np.random.default_rng(2027010104);out={};m=0;worst=0.
for J in (2,3,7,11,16,31):
 ks=np.arange(1,J+1);theta=2*np.pi*np.arange(J)/J
 for E in (.45,1.9,5.7):
  for delta in (.012,.31,1.04):
   V=np.sqrt(E/J)*np.exp(1j*np.outer(delta+theta,ks)); G=V@V.conj().T
   assert np.max(abs(G-E*np.eye(J)))<2e-13
   z=(rng.normal(size=J)+1j*rng.normal(size=J))/np.sqrt(2); y=V.conj()@z/np.sqrt(E)
   i=int(J*rng.random()); aa=V.conj()@(z+V[i])/np.sqrt(E)
   assert np.max(abs(aa-y-np.sqrt(E)*np.eye(J)[i]))<3e-13
   for off in (0.,.04):
    L1=logsumexp(2*(np.exp(-1j*off*ks)*z @ V.conj().T).real-E)-np.log(J)
    scores=np.sqrt(2)*(V.conj()@(np.exp(-1j*off*ks)*z)/np.sqrt(E)).real
    L2=logsumexp(np.sqrt(2*E)*scores-E)-np.log(J);worst=max(worst,abs(L1-L2));assert abs(L1-L2)<8e-13;m+=1
out.update(conditional_DFT_real_likelihoods=m,worst_dft_log_err=float(worst))
# Direct numerical Gaussian integration; avoid asymptotic CLT and integrate completed squares on an independent grid.
counts=0;small=0.;normal=lambda x: math.exp(-x*x/2)/math.sqrt(2*math.pi)
for logJ in (2,6,16,40,120,400):
 b=(2*logJ)**.5
 for h in (-1.3,-.4,0.,.75,1.9):
  s=b+h
  # tilted first and second subdensity integrals as direct quadratures in x-b to control deep Gaussian tails
  val=quad(lambda u:math.exp(s*(b+u)-s*s/2-(b+u)**2/2)/math.sqrt(2*math.pi),-100.,0.,epsabs=4e-13)[0]
  sec=quad(lambda u:math.exp(2*s*(b+u)-s*s-(b+u)**2/2-logJ)/math.sqrt(2*math.pi),-100.,0.,epsabs=4e-13)[0]
  closed=math.exp(s*s-logJ+log_ndtr(b-2*s))
  assert abs(val-ndtr(-h))<1e-10 and abs(sec-closed)<1e-10
  if 2*s>b: assert sec < math.exp(-h*h)/(math.sqrt(2*math.pi)*(2*s-b))+1e-11
  assert abs((s*s-logJ-(2*s-b)**2/2)+h*h)<1e-10
  counts+=1;small=max(small,abs(sec-closed))
out.update(truncated_likelihood_quadratures=2*counts,worst_second_moment_err=float(small))
# Samplewise exact full continuous/residual-discrete mixture using the same product-grid quadrature.
count=0
for J in (3,7,13,22):
 j=np.arange(1,J+1); M=52
 for _ in range(10):
  E=rng.uniform(.15,4); y=(rng.normal(size=J)+1j*rng.normal(size=J))/math.sqrt(2)
  th=2*np.pi*np.arange(J*M)/(J*M);u=th[:,None]*j[None,:]
  logs=2*math.sqrt(E/J)*(np.exp(-1j*u)@y).real-E; b=(2*np.log(J))**.5
  ltrue=logsumexp(logs)-np.log(J*M); chunks=[]
  below_sum=0
  for r in range(M):
   down=logs[r::M];chunks.append(logsumexp(down)-np.log(J))
   below_sum+=np.sum(np.exp(down[(down+E)/math.sqrt(2*E)<=b]))/(J*M)
  assert abs(ltrue-(logsumexp(chunks)-np.log(M)))<2e-14
  assert abs(below_sum-np.exp(logs[(logs+E)/math.sqrt(2*E)<=b]).sum()/(J*M))<1e-13
  count+=1
out['continuous_phase_mixtures_and_positive_splittings']=count
# Genuine unitary point spectra. Independent energy identity: infinite Fourier sum = exact pair potentials summed over q-geometric temperatures.
def make(N,t,J,E,lam):
 j=np.arange(1,J+1); q=np.exp(-t)
 u=lam*np.exp(j*t/2)*np.sqrt(j*(1-q**j)*E/J);tf=2*np.pi*(np.arange(N)+.5)/N
 assert 2*abs(u).sum()<N
 th=tf.copy()
 for _ in range(22):
  phase=th[:,None]*j; corr=(th+2/N*np.sin(phase)@(u/j)-tf)/(1+2/N*np.cos(phase)@u)
  th-=corr
 assert np.max(abs(th+2/N*np.sin(th[:,None]*j)@(u/j)-tf))<3e-14
 assert np.min(np.diff(th))>0.
 jj=np.arange(1,int(70/t)+2); pp=np.exp(1j*np.outer(jj,th)).sum(1);mu=np.exp(-jj*t/2)*pp/np.sqrt(jj*(1-q**jj))
 return th,mu
def pairenergy(th,t):
 q=math.exp(-t); z=np.exp(1j*(th[:,None]-th[None,:]))
 ans=0.
 for m in range(1,int(41/t)+2): ans-=np.log1p(-q**m*z).real.sum()
 return ans
series=0;maxtail=0
for N in (81,131,227):
 for t in (.31,.53,.74):
  for E in (.65,1.45):
   J=4; f=lambda lam:np.vdot((mu:=make(N,t,J,E,lam)[1]),mu).real-E
   lo,hi=.83,1.17; assert f(lo)<0<f(hi)
   lam=brentq(f,lo,hi,xtol=1e-13); th,mu=make(N,t,J,E,lam)
   tar=np.r_[np.full(J,np.sqrt(E/J)),np.zeros(len(mu)-J)]
   maxtail=max(maxtail,float(np.linalg.norm(mu-tar)))
   assert abs(pairenergy(th,t)-E)<4e-10
   phi=(.35-np.angle(np.exp(1j*sum(th))))/N; rr=th+phi
   assert abs(np.exp(1j*sum(rr))-np.exp(.35j))<2e-12
   assert abs(pairenergy(rr,t)-E)<3e-10 and np.max(abs(mu[:J]-tar[:J]))<9e-4
   series+=1
out.update(genuine_exact_energy_brackets_and_pair_potential_fits=series,largest_full_shape_l2_error=float(maxtail))
print(json.dumps(out,indent=2,sort_keys=True))
