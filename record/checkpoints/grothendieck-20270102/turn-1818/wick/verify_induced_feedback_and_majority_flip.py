import json,numpy as np
rng=np.random.default_rng(20270102)
cnt={'feedback':0,'phase_budget':0,'compression':0,'mixture':0};errs={k:0. for k in cnt}
def check(k,e,tol):
 cnt[k]+=1;errs[k]=max(errs[k],float(e));
 if not e<=tol: raise RuntimeError((k,e,tol))
for n in (3,7,17):
 for _ in range(10):
  q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); Q=q@np.diag(np.diag(r)/np.abs(np.diag(r)))
  A=Q[:-1,:-1];B=Q[:-1,-1:];C=Q[-1:,:-1];D=Q[-1,-1]
  def V(w):return A+B@(w*C)/(1-w*D)
  for ph in (.1,1.3,4.1):
   w=np.exp(1j*ph);R=V(w)@V(1).conj().T
   ref=((w-D.conjugate())/(1-w*D))/((1-D.conjugate())/(1-D))
   check('feedback',abs(np.linalg.det(R)-ref),1e-10)
   check('feedback',np.linalg.norm(R.conj().T@R-np.eye(n-1)),1e-10)
   check('feedback',np.linalg.svd(R-np.eye(n-1),compute_uv=False)[1],1e-10)
# D(z)=a z^k scalar Schur. Mean Poisson kernel exact and integrated feedback phase.
th=np.arange(200000)*2*np.pi/200000
for a in (.1,.8,.99):
 for k in (1,5,13):
  D=a*np.exp(1j*k*th)
  for ph in (.2,2.):
   P=(1-abs(D)**2)/abs(1-np.exp(1j*ph)*D)**2
   check('phase_budget',abs(P.mean()-1),1e-10)
# Exact rotated port compression against diagonal H.
for n in (11,23,41):
 k=3;r=5;theta=rng.uniform(-np.pi,np.pi,n);hh=1/np.tan((theta-.17)/2)
 p,_=np.linalg.qr(rng.normal(size=(n-k,r))+1j*rng.normal(size=(n-k,r)))
 P=np.r_[np.zeros((k,r)),p];E=np.eye(n)[:,:k]
 a=r/n;cs=np.r_[np.ones(k)*np.sqrt(1-a),np.ones(r-k)];sn=np.sqrt(a)
 Pnew=P*cs;Pnew[:,:k]+=sn*E
 Hnew=Pnew.conj().T@(hh[:,None]*Pnew);Hold=P.conj().T@(hh[:,None]*P)
 ref=cs[:,None]*Hold*cs[None,:]+np.diag(np.r_[a*hh[:k],np.zeros(r-k)])
 check('compression',np.linalg.norm(Hnew-ref),1e-10)
# Exact Poisson phase density from Cauchy scaling.
for eps in (.03,.1,.25,.49):
 s=(1-eps)/eps;q=1-2*eps;ph=np.linspace(.0001,2*np.pi-.0001,1000)
 density=s/(s*s*np.sin(ph/2)**2+np.cos(ph/2)**2)
 ref=(1-q*q)/(1+q*q-2*q*np.cos(ph))
 check('mixture',np.max(abs(density-ref)),1e-10)
print(json.dumps({'counts':cnt,'max_errors':errs},sort_keys=True))
