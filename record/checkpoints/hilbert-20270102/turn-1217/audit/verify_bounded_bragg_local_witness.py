"""Finite discrete common-origin identities, sine-kernel variances and adverse rare spikes."""
import itertools,math,json
import numpy as np
from scipy.integrate import quad
from scipy.special import sici
from collections import Counter
from fractions import Fraction as H
if not __debug__: raise RuntimeError("fail closed")
cnt=Counter(); ex={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 cnt[k]+=1
# Exact scalar tail/cancellation for arbitrary finite normalized observations.
for m in range(1,7):
 for a,b in itertools.product(range(3*m+1),repeat=2):
  c=3*m-a-b
  if c<0:continue
  C=(a,b,c)
  ck('exact_mass_balance',sum(max(0,t-m) for t in C)==sum(max(0,m-t) for t in C))
  for t in set(C):
   for f in {0,t//2,t}:
    ck('exact_bounded_clip',0<=min(f,m)+max(0,m-t)<=m and f<=min(f,m)+max(0,t-m))
   for f in {0,t+m,(t+m)//2}:
    ck('exact_centered_clip',0<=min(f,2*m)+max(0,m-t)<=2*m and f<=min(f,2*m)+max(0,t-m))
rng=np.random.default_rng(706314)
def project(q,step,k,length,save=None):
 Q=len(q);N=sum(q); xx=np.arange(Q);d=((xx+Q//2)%Q-Q//2)/step
 # Unitary-period grid, possibly shorter than the physical window:
 # use enough periodic images, and smooth by a symmetric triangular average.
 den=np.zeros(Q)
 for sh in range(-math.ceil(length/(2*N))-1,math.ceil(length/(2*N))+2):
  den+=(abs(d+sh*N)<=length/2)
 den=(np.roll(den,1)+2*den+np.roll(den,-1))/4;den*=step/sum(den)
 e=np.exp(2j*np.pi*k*xx/Q);g=e*den
 def cr(h):return np.fft.ifft(np.fft.fft(q)*np.conj(np.fft.fft(np.conj(h))))
 C=cr(den).real; f=cr(g); a=sum(g)/step; bragg=q@e/N
 j=np.minimum(abs(f),1)+np.maximum(0,1-C);j0=(np.minimum(abs(f-a),2)+np.maximum(0,1-C))/2
 ck('true_common_origin_fourier',abs(np.dot(e,f)/Q-bragg)<2e-10 and abs(C.mean()-1)<2e-10)
 ck('entire_origin_witness',np.max(j)<1+2e-10 and np.max(j0)<1+2e-10 and np.min(j)>-1e-10 and np.min(j0)>-1e-10 and j.mean()+2e-10>=abs(bragg) and 2*j0.mean()+2e-10>=abs(bragg))
 if save:
  ex[save]=dict(coefficient=round(float(abs(bragg)),7),uncorrected=round(float(np.minimum(abs(f),1).mean()),7),corrected=round(float(j.mean()),7),centered=round(float(j0.mean()),7))
for N in (13,41,97,211):
 step=20;Q=N*step
 for kind in ('random','regular','spike','doublet'):
  q=np.zeros(Q);ix=rng.integers(0,Q,N) if kind=='random' else (np.arange(N)*step if kind=='regular' else np.zeros(N,int) if kind=='spike' else np.r_[np.zeros(N//2,int),np.full(N-N//2,13,int)])
  np.add.at(q,ix,1)
  for k in (1,2,N,N+3,2*N-1):
   for l in (2.,8.,12.5,N+1.5):project(q,step,k,l,'rare_spike' if (N,kind,k,l)==(211,'spike',1,2.) else None)
ck('rare_spike_requires_compensation',ex['rare_spike']['coefficient']>.99999 and ex['rare_spike']['uncorrected']<.02 and ex['rare_spike']['corrected']>.98)
for n in (1,2):
 N=41**n;step=10;Q=N*step;q=np.zeros(Q);q[0]=1
 for l in range(1,n+1):
  T=5*41**(l-1);q[np.arange(T)*Q//T]+=8
 k=14*(5*N//41);project(q,step,k,697/70,'actual_bare_'+str(n))
for L in np.r_[np.linspace(.35,6,40),np.linspace(6,60,30),697/70,164]:
 # Direct finite-interval sine projection covariance integral, separately
 # checked against the exact Ci/Si expression from integration by parts.
 var=L-2*quad(lambda x:(L-x)*np.sinc(x)**2,0,L,epsabs=1e-10,limit=550)[0]
 si,ci=sici(2*np.pi*L)
 form=(1-np.cos(2*np.pi*L)+2*np.pi*L*(np.pi/2-si)+np.euler_gamma+np.log(2*np.pi*L)-ci)/np.pi**2
 cap=(3+2*np.log(np.pi*L))/np.pi**2
 ck('exact_sine_count_variance',abs(var-form)<3e-10 and 0<=var<cap)
 if abs(L-697/70)<1e-10:ex['short_window_sine_upper_with_exact_count']=round(float(1/np.sqrt(L)+np.sqrt(var)/(2*L)),9)
lo=H(5933297,15600000);rad=H(1,50);L=H(697,70); t=H(70,41)
ck('literal_exact_constants',L+2*rad<10 and L*t==17 and 164*t==280 and lo>H(380,1000) and 1-28*H(22,7)/10000>H(991,1000))
ck('short_upper',1/np.sqrt(9.9)+np.sqrt(3+2*3.47)/(2*3.14*9.9)<.369 and float(lo)-3/(2*np.sqrt(164))>.26)
print(json.dumps(dict(total=sum(cnt.values()),checks=dict(cnt),examples=ex),sort_keys=True,indent=2))
