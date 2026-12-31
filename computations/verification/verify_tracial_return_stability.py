if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite two-end spectral measure computed in the physical and the energy Weyl bases."""
import itertools,math,json
import numpy as np
from collections import Counter
rng=np.random.default_rng(2832662);c=Counter();mx={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 c[k]+=1
def peak(k,v):mx[k]=max(mx.get(k,0.),float(v))
def unitary(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@(np.diag(np.diag(r)/abs(np.diag(r))))
def apert(n):
 d=np.array(list(itertools.product(range(n),repeat=2)));g=abs(d[:,None,:]+n*np.array(list(itertools.product(range(-3,4),repeat=2)))[None,:,:]);p=np.exp(-(np.pi/(2*n))*(g*g).sum(2)).sum(1)
 w=np.array([np.diag(np.exp(2j*np.pi*a*np.arange(n)/n))@np.roll(np.eye(n),b,axis=0) for a,b in d])
 return w,p
def spec(u,p,w):
 z,B=np.linalg.eig(u);A=z[:,None]/z;phase=np.angle(A).ravel()
 n=len(z);E=np.einsum('ai,pab,bj->pij',B.conj(),w,B).reshape((n*n,n*n))/math.sqrt(n)
 D=(E.T*p)@E.conj(); weights=abs(D)**2/n; differences=phase[:,None]-phase
 ck('positive-charge-spectral-mass',abs(weights.sum()-sum(p*p)/n)<6e-13)
 return np.angle(np.exp(1j*differences)),weights
def coeffs(wts,ph,k):return [float((wts*np.cos(l*ph)).sum()) for l in k]
def direct(u,p,w,m):
 V=np.linalg.matrix_power(u,m);M=np.einsum('eab,dab->ed',w.conj(),V@w@V.conj().T)/len(u)
 return np.sum(p[:,None]*abs(M)**2*p)/len(u)
for n in (3,5,7,9):
 w,p=apert(n);nr=math.sqrt(n);K=2*math.sqrt(p.max()*sum(p)/n)
 for noise in (1e-5,.011,.13,.81):
  u=unitary(n);B=unitary(n);v=u@(B*np.exp(1j*noise*rng.normal(size=n)))@B.conj().T*np.exp(1j*1.72)
  phase=np.trace(u.conj().T@v);eps=np.linalg.norm(v-u*(phase/abs(phase)))/nr
  for x in (u,v,u*np.exp(.63j)):
   ph,wt=spec(x,p,w);s=coeffs(wt,ph,range(-15,16))
   for j,a in enumerate(s):
    k=j-15;ck('physical-Weyl-return-matches-positive-double-charge-measure',abs(direct(x,p,w,k)-a)<7e-13)
    ck('true-nonnegative-even-coefficients',a>-3e-14 and abs(a-s[30-j])<2e-14)
   for h in (1,2,3,7,14):
    peak0=sum((1-abs(m)/h)*s[m+15] for m in range(1-h,h))
    for angle in (.19,1.3,-1.7,2.7):
     fitted=sum((1-abs(m)/h)*s[m+15]*np.cos(m*angle) for m in range(1-h,h))
     ck('central-Fejer-dominates-every-shift',fitted<=peak0+2e-13)
     mask=abs(np.angle(np.exp(1j*(ph-angle))))<=1/h
     ck('central-Fejer-caps-displaced-mass',wt[mask].sum()<=np.pi*np.pi*peak0/(4*h)+1e-13)
    for T in (h,h+3,2*h+3):
     for start in range(-42,45,11):
      loc=sum(coeffs(wt,ph,range(start+1,start+T+1)))/T
      ck('positive-calendar-from-origin-only-prefix',loc<=4*sum(s[15-h:16+h])/h+2e-13)
  for m in range(-13,14):
   a=math.sqrt(direct(u,p,w,m));b=math.sqrt(direct(v,p,w,m))
   ck('quantitative-square-root-normalized-HS-Lipschitz',abs(a-b)<=K*abs(m)*eps+4e-14)
   if m!=0:peak('max-fraction-of-Lipschitz-envelope',abs(a-b)/(K*abs(m)*eps))
   ck('exact-constant-phase-invariance',abs(a-math.sqrt(direct(np.exp(2.07j)*u,p,w,m)))<5e-14)
# Real uncentered EKB finite coordinate rounding, reproducing the purely geometric count warning.
for n in (71,121,203,331,1001,2029):
 for k in (3,5,11,17,31):
  rows=np.arange(n);z=(np.floor(rows*k/n)+.23)/k+1e-13*np.sin(1.7*rows);z%=1
  for phase in np.linspace(0,1.1/n,34):
   bins=np.bincount(np.floor(n*((z+phase)%1)).astype(int),minlength=n)
   ck('tiny-tooth-offset-independent-original-count-obstruction',sum(bins*bins)/n>=n/(2*k))
  # Probability that a common uniformly shifted window of given angular width hits any label:
  for w0 in (1e-4,.21,.7):
   gaps=np.diff(np.r_[np.sort(z),min(z)+1]);U=sum(np.minimum(gaps,2*w0/n))
   ck('common-origin-empty-despite-unit-first-intensity',U<=2*k*w0/n+1e-10)
# Without coefficient nonnegativity, a measure supported away from zero can have nonvanishing absolute return.
for k in range(3,62):
 a=2*np.pi/k
 ck('absolute-coefficient-negative-control',abs(np.mean(np.exp(1j*np.arange(k)*a)))<5e-14 and np.mean(abs(np.cos(np.arange(k)*a)))>.42)
print(json.dumps({'source':'d326133e11d94156f2bb089388bef6611053e96a446f215662bb7898911e0231','scope':'author finite physical Weyl return, true positive double-charge measure, gauge/rate and rounding tests; not an original microscopic limit','checks':dict(c),'maxima':mx},indent=2,sort_keys=True))
