import json,itertools
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(3113)
checks={};errs={}
def ck(k,x,tol=2e-10):
 checks[k]=checks.get(k,0)+1;errs[k]=max(errs.get(k,0),float(abs(x)));assert abs(x)<tol,(k,x)
def le(k,x,tol=2e-10):
 checks[k]=checks.get(k,0)+1;errs[k]=max(errs.get(k,0),float(max(0,x)));assert x<tol,(k,x)
op=lambda a:np.linalg.norm(a,2)
def unitary(n):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a);return q*np.diag(r).conj()/abs(np.diag(r))
ratios=[]
for n in (4,7,10):
 p=n//2;P=np.diag([1.]*p+[0.]*(n-p));Q=np.eye(n)-P
 for _ in range(5):
  # Actual algebra fixture: both U and R have O(eta) crossblock and R nearly supported P.
  off=rng.normal(size=(p,n-p))+1j*rng.normal(size=(p,n-p));off=off/op(off)
  H=np.block([[np.zeros((p,p)),off],[off.conj().T,np.zeros((n-p,n-p))]])
  base=np.zeros((n,n),complex);base[:p,:p]=unitary(p);base[p:,p:]=unitary(n-p)
  R0=np.diag([.8]*p+[0.]*(n-p));prev=None
  for eta in (.02,.01,.005,.0025):
   rot=expm(1j*eta*H);R=rot@R0@rot.conj().T;U=rot@base@rot.conj().T;Lc=R@U@R;K=P@U@P;L=P@R@P@K@P@R@P
   eps=max(op(Q@R),op(Q@U@R),op(Q@U.conj().T@R));le('ambient_leakage',eps-3*eta)
   left=P@Lc@P-L;right=P@R@Q@U@R@P+P@R@P@U@Q@R@P;ck('two_crossing_expansion',op(left-right))
   le('two_crossing_bound',op(left)-3*eps**2)
   for ell in (1,2,4,8,16):
    pl=P@np.linalg.matrix_power(Lc,ell)@P;ll=np.linalg.matrix_power(L,ell);le('power_two_crossing',op(pl-ll)-4*ell**2*eps**2)
    le('offblock_power',op(Q@np.linalg.matrix_power(Lc,ell)@P)-ell*eps)
   if prev is not None:ratios.append(prev/(op(left)+1e-300))
   prev=op(left)
# Smooth even nonnegative bump on a calibrated support, sampled cyclic autocorrelation.
n=32768;t=2*np.pi*np.arange(n)/n;t=(t+np.pi)%(2*np.pi)-np.pi;r=.35
psi=np.zeros(n);inside=np.abs(t)<r;psi[inside]=np.exp(-1/(1-(t[inside]/r)**2));hat=np.fft.fft(psi);p=abs(hat)**2/(abs(hat)**2).sum();g=np.fft.ifft(p*n).real
ck('Fourier_probability_sum',p.sum()-1);ck('g_at_one',g[0]-1);le('g_nonnegative',-g.min());le('g_maximum',g.max()-1)
le('g_support',np.max(abs(g[np.abs(t)>2*r+2*np.pi/n])),2e-10)
ns=np.fft.fftfreq(n,1/n);le('g_quadratic',np.max(1-g-.5*np.sum(p*ns**2)*abs(np.exp(1j*t)-1)**2),2e-10)
# Convex positive word and swap trace exact finite check with a finite symmetric integer law.
for d in (2,3):
 A,B,U=unitary(d),unitary(d),unitary(d);S=np.eye(d**4).reshape(d*d,d*d,d**4).transpose(1,0,2).reshape(d**4,d**4)
 def adj(v):return np.kron(v,v.conj())
 law=[(-1,.2),(0,.6),(1,.2)]
 def mixed(v,k):return np.kron(adj(np.linalg.matrix_power(v,-k)),adj(np.linalg.matrix_power(v,k)))
 g1=sum(p*mixed(A,k) for k,p in law);g2=sum(p*mixed(B,k) for k,p in law);R=g1@g2@g2@g1;L=R@np.kron(adj(U),adj(U))@R
 # Word law for one date uses 8 exponents, calculate actual physical products and average swap trace.
 avg=0.;mass=0.
 for word in itertools.product(law,repeat=8):
  ex=[x[0] for x in word];w=np.prod([x[1] for x in word]);v1=np.eye(d,dtype=complex);v2=v1.copy()
  seq=[(A,ex[0]),(B,ex[1]),(B,ex[2]),(A,ex[3]),(U,None),(A,ex[4]),(B,ex[5]),(B,ex[6]),(A,ex[7])]
  for v,k in seq:
   v1=v1@(v if k is None else np.linalg.matrix_power(v,-k));v2=v2@(v if k is None else np.linalg.matrix_power(v,k))
  avg+=w*abs(np.trace(v1@v2))**2;mass+=w
 ck('word_mass',mass-1);ck('word_swap_positive_trace',np.trace(S@L)-avg,2e-9)
print(json.dumps({'checks':checks,'max_error_or_positive_violation':errs,'quadratic_halving_ratios_range':[min(ratios),max(ratios)],'scope':'finite algebra and calibrated bump FFT; exact autocorrelation proof is analytic; positive word finite synthetic law, no native stationarity or signed full residual'},indent=2))
