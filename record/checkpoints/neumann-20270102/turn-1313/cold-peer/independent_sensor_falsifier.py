"""Independent QA: new DPP, oscillatory cancellation, tail, weak/not-UI and open-sensor controls."""
import numpy as np, math,json
from collections import Counter
from fractions import Fraction as Q
from itertools import product
C=Counter(); neg=Counter()
def ck(k,b,n=1):
 if not bool(b):raise ArithmeticError(k)
 C[k]+=n
def adverse(k,b):
 if bool(b):neg[k]+=1
# Projection DPP bracket Tr(P M_-k (1-P) M_j P) from the actual Fourier basis 0..N-1, no character/permutation formula.
for n in range(1,21):
 for j,k in product(range(1,29),repeat=2):
  cov=sum(1 for a in range(n) if a+j>=n and a+j-k==a)
  ck('DPP covariance HF overflow retained',cov==(min(n,j) if j==k else 0))
  adverse('large-frequency diagonal is NOT j',j==k and cov<j)
# Count integer points in a projected cosine small-ball in equal grids; permutation x->Mx preserves grid if gcd=1.
D=4093;x=np.arange(D)/D
for m,phase,level in product([1,4,23,547],[.0,.1414213,.49],[.01,.07,.29,.61,.90]):
 y=np.cos(2*np.pi*(m*x+phase)); q=float(np.mean(abs(y)<=level)); b=2*math.asin(level)/math.pi
 ck('arcsine two-interval grid',abs(q-b)<=4/D); adverse('large variance alone not escape',np.mean(abs(y)<.29)>.1)
# Independent weak-only law construction. Add rare compensating atom, preserve every bounded Lipschitz norm test.
for k,a in product(range(1,18),[3,7,24]):
 eps=Q(1,2*k+3); bad=-Q(a)*(1-eps)/eps
 ck('rare centering exact',(1-eps)*a+eps*bad==0)
 for t in range(-10,11):
  f=lambda x:max(Q(-1),min(Q(1),x-Q(t,3)))
  ck('nonzero-mean target bounded tests',abs((1-eps)*f(Q(a))+eps*f(bad)-f(Q(a)))<=2*eps)
 adverse('Wasserstein or moment upgrade fails',((1-eps)*abs(a)+eps*abs(bad))>=a)
# High-fidelity same-origin waveform test with phase-sensitive coefficients and nonreal amplifier.
for d in [1,2,4,6]:
 for M,theta,eta in product([4,8,19,53],[.05,.17,.27],[.02,.04]):
  R=1.207;s=.095;L=R*np.exp(2j*np.pi*theta);t=np.arange(211)/211
  g=np.array([(.33+1j*.47)**j for j in range(1,d+1)]); v=np.arange(1,d+1)*M; coeff=np.exp(eta*M)*g/L**v; err=.37*np.exp(1j*.58*v)*.49**v+.1*np.cos(v)/M; p=L**v+err; W=np.exp(2j*np.pi*np.outer(t,v)); pred=2*np.real(W@(coeff*p))*np.exp(-eta*M); truth=2*np.real(W@g); bound=2*np.dot(abs(g),R**(-v)*abs(err));ck('common-coordinate exact complex cancellation',np.max(abs(pred-truth))<=bound+2e-13,211)
  cost=2*np.dot(abs(coeff),np.exp(s*v)); bound=2*np.sum(abs(g))*np.exp((eta+s-np.log(R))*M);ck('strip budget correct worst first harmonic',cost<=bound+2e-13)
  bad=2*np.real(W@(coeff*np.abs(p)))*np.exp(-eta*M);adverse('absolute amplifier loses phasors',np.max(abs(bad-truth))>.1)
# Determinant-one two-dimensional rotation diagonal times rank-1 non-orthogonal output. Direct eigenvalue phases not singular values.
for t,a,b in product([.07,.27,.39],[.11,.42,.67],[-.35,.03,.256]):
 U=np.diag(np.exp(2j*np.pi*np.array([a,b])));q=np.array([np.cos(t),np.sin(t)*np.exp(1j*t)]);P=np.outer(q,q.conj());T=P@U@P;cnorm=np.linalg.svd(T-U,compute_uv=False).sum();ck('unscaled trace norm bound',cnorm<=2+1e-14)
 for j in range(1,20):
  tt=np.trace(np.linalg.matrix_power(T,j)); closed=np.trace(np.linalg.matrix_power(U,j));port=q.conj()@U@q
  ck('complex resonance powers',abs(tt-port**j)<4e-14);ck('actual pointwise contraction bound',abs(tt-closed)<=j*cnorm+1e-14);adverse('singular value cannot replace port eigenvalue',abs(tt-abs(port)**j)>.1)
# Full exact rational literal gain, including a failure of normalized Haar-scale or floating-point cancellation.
tau=Q(1,10**80);r=1-19*tau;ck('gain strict at literal tau',(r*(1+38*tau)-1)/tau==19-722*tau);adverse('double resolves no gain',float(r*(1+38*tau))==1)
for k in ['large-frequency diagonal is NOT j','large variance alone not escape','Wasserstein or moment upgrade fails','absolute amplifier loses phasors','singular value cannot replace port eigenvalue','double resolves no gain']: ck('required counter '+k,neg[k]>0)
print(json.dumps({'status':'PASS','checks':dict(C),'operations':sum(C.values()),'countercontrols':dict(neg),'scope':'finite algebra and source implications, not empirical sampling of actual asymptotic dimension blocks'},sort_keys=True,indent=2))
