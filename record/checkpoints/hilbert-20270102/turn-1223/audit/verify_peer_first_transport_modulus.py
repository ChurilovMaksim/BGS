"""Hard count event sweep, direct Hilbert vectors and independent long-pileup/weakly-invisible adverse."""
import math,itertools,collections,json
import numpy as np
from fractions import Fraction as F
if not __debug__: raise RuntimeError('fail closed')
cnt=collections.Counter();info={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 cnt[k]+=1
def hard(x,y,N,L):
 # exact piecewise constant common-origin count difference, with ties
 from collections import defaultdict
 ev=defaultdict(int)
 for arr,sgn in ((x,1),(y,-1)):
  for a in arr:
   ev[round(float(a)%N,10)]-=sgn;ev[round(float(a-L)%N,10)]+=sgn
 ev[0]+=0
 at=sorted(ev);val=sum(0<=a%N<L for a in x)-sum(0<=a%N<L for a in y)
 # choose a point in the first open segment to fix the zero-mode exactly.
 z=(at[0]+(at[1] if len(at)>1 else N))/2
 val=sum((a-z)%N<L for a in x)-sum((a-z)%N<L for a in y)
 out=(at[1]-at[0] if len(at)>1 else N)*val**2
 for j in range(1,len(at)):
  val+=ev[at[j]];out+=((at[j+1] if j+1<len(at) else N)-at[j])*val**2
 return out/N
def band(x,N):
 m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)
 A=np.maximum(0,4-16*abs(m/N-1.5))
 out=np.zeros(len(m),complex)
 for j in range(0,len(x),64):out+=np.exp(2j*np.pi*np.outer(np.asarray(x[j:j+64])/N,m)).sum(axis=0)
 return out*A/N
rng=np.random.default_rng(411995)
for k in range(5,10):
 N=2**k;x=np.concatenate([np.arange(0,N,2**j) for j in range(1,k+1)]+[[0]]).astype(float);fx=band(x,N);d=np.arange(N)
 for r in range(12):
  y=x.copy();ix=rng.choice(N,size=math.ceil(N/(5+r)),replace=False)
  if r%3==0:y[ix]+=rng.uniform(-.45,.45,len(ix))
  elif r%3==1:
   dest=rng.integers(0,N);ds=(dest-x+N/2)%N-N/2;ix=np.argsort(abs(ds))[:max(1,int(N**.4))];y[ix]=dest+.222
  else:
   ix=np.where(x==0)[0];y[ix]+=1/3
  eps=np.mean(abs((x-y+N/2)%N-N/2));q=eps*math.log(2/eps)
  for L in (.25,1,1.5):ck('hard_counts_lacunary_transports',hard(x,y,N,L)<100*q+1e-8)
  ck('true_whole_vector_lacunary',np.linalg.norm(band(y,N)-fx)**2<400*q+1e-8 and 0<eps<=.5)
  if r%3==2:ck('exact_sharp_count_ratio',abs(hard(x,y,N,1)-2*((k+1)**2)/(3*N))<1e-8)
for n in range(1,112):
 N=41**n;m0=8*n+1;eps=F(m0,3*N);count=F(2*m0**2,3*N);ratio=float(count/eps)/math.log(float(2/eps))
 ck('literal_deep_tooth_sharpness',ratio>3 and ratio<10)
 if n in (1,2,3):
  f=np.arange((5*N+3)//4,(7*N)//4+1);t=f/N;v=np.sum((np.maximum(0,4-16*abs(t-1.5))*abs(np.exp(2j*np.pi*t/3)-1))**2)/N
  ck('literal_deep_tooth_full_band',v>8 and v<12)
# Independent geometric packing for low layers and force-charged
# high-destination bins; base dyadic source is actual, not a histogram.
n=14;N=2**n;x=np.concatenate([np.arange(0,N,2**j) for j in range(1,n+1)]+[[0]])
for k in (64,128,191,256,387,520,777):
 alpha=1/64
 for center in (0,1.5,15,37.25,511.9,2048):
  old=0;coarse=[]
  for j in range(1,n+1):
   pitch=2**j;pos=np.arange(0,N,pitch)
   use=pos[abs((pos-center+N/2)%N-N/2)<=alpha*k+.5]
   if pitch<k:old+=len(use)
   else:coarse.extend(use)
  ck('genuine_coarse_grid_packing',old<=k/4 and len(set(coarse))<=1)
# Genuine CUE seeds (not the arithmetic comb). Demonstrate actual
# phase-selected cross term and small-rank no-cost-collapse mechanism.
for N in (48,64,96,120):
 M=math.floor(math.sqrt(N));A=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
 W,R=np.linalg.qr(A);W=W@np.diag(np.diag(R)/abs(np.diag(R)))
 x=np.sort(np.angle(np.linalg.eigvals(W))%(2*np.pi))*N/(2*np.pi)
 rem=[];last=-2
 for i,a in enumerate(x):
  if a-last>1.3 and a<N-2 and len(rem)<M:rem.append(i);last=a
 ck('true_CUE_separated_removals',len(rem)==M)
 old=np.delete(x,rem);fo=band(old,N);tgrid=np.arange(4*N)/4
 score=np.array([np.vdot(fo,band([t],N)*M).real for t in tgrid])
 ck('periodic_cross_term_exact_average',abs(score.mean())<1e-9 and score.max()>=0)
 t=tgrid[np.argmax(score)];G=band([t],N)*M
 v=np.linalg.norm(fo+G)**2;right=np.linalg.norm(fo)**2+np.vdot(G,G).real
 ck('adverse_simple_collapse_positive_energy',v>=right-1e-10)
 y=t+(np.arange(M)-(M-1)/2)*1e-7/M
 ck('simple_nearby_patch',len(np.unique(y))==M and np.linalg.norm(band(y,N)-G)<1e-5)
 info[str(N)]=round(float(v-right),6)
print(json.dumps(dict(total=sum(cnt.values()),checks=dict(cnt),actual_CUE_positive_cross_terms=info),indent=2,sort_keys=True))
