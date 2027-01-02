import numpy as np, json
from scipy.special import eval_hermite,factorial
rng=np.random.default_rng(20270102)
checks=dict(kernel=0,hermite_orthonormal=0,eigenvalues=0,trace=0,interlacing=0,sharp_lower=0)
maxerr=0.
for tau in (.51,.6,.75,.9,.98):
 s=tau/(1+np.sqrt(1-tau*tau));omega=1/np.sqrt(1-tau*tau)
 lam=np.sqrt(1-s*s)/(2*np.sqrt(np.pi)*(1-tau*tau)**.25)
 trace=1/(2*np.sqrt(np.pi)*np.sqrt(1-tau))
 assert abs(lam/(1-s)-trace)<1e-10
 checks['trace']+=1
 # fine compact quadrature captures small tail, exact untruncated formula independent
 x=np.linspace(-9,9,401);h=x[1]-x[0]
 G=np.exp(-(x[:,None]**2-2*tau*x[:,None]*x[None,:]+x[None,:]**2)/(2*(1-tau*tau)))/(2*np.pi*np.sqrt(1-tau*tau))
 D=h*G
 ev,vec=np.linalg.eigh(D);ev=ev[::-1]
 for n in range(10):
  e=abs(ev[n]-lam*s**n)
  if e>1e-6:raise RuntimeError(('eigen',tau,n,e))
  maxerr=max(maxerr,e);checks['eigenvalues']+=1
 ps=np.array([(omega/np.pi)**.25/np.sqrt(2.**n*factorial(n))*eval_hermite(n,np.sqrt(omega)*x)*np.exp(-omega*x*x/2)*np.sqrt(h) for n in range(10)]).T
 if np.linalg.norm(ps.T@ps-np.eye(10))>1e-6:raise RuntimeError('hermite gram')
 checks['hermite_orthonormal']+=100
 e=np.linalg.norm(D@ps-ps*(lam*s**np.arange(10))[None,:])
 if e>1e-6:raise RuntimeError('mehler')
 checks['kernel']+=10
 # finite diagonal exact rank-one interlacing and sharpness
 d=lam*s**np.arange(30)
 for _ in range(60):
  l=(rng.normal(size=30)+1j*rng.normal(size=30))*rng.uniform(.01,2)
  neg=-np.linalg.eigvalsh(-np.diag(d)+np.outer(l,l.conj()))
  neg=np.maximum(neg,0)
  if np.any(neg[:-1]+1e-9<d[1:]) or np.any(neg-d>1e-9):raise RuntimeError('interlacing')
  if neg.sum()+1e-9<d[1:].sum():raise RuntimeError('negative mass')
  checks['interlacing']+=29
 l=np.zeros(30);l[0]=np.sqrt(2*d[0]);negative=np.maximum(-np.linalg.eigvalsh(-np.diag(d)+np.outer(l,l)),0)
 if abs(negative.sum()-d[1:].sum())>1e-9:raise RuntimeError('sharp')
 checks['sharp_lower']+=1
print(json.dumps({'checks':checks,'max_error':round(float(maxerr),12)},sort_keys=True))
