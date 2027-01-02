import numpy as np,json
rng=np.random.default_rng(20270102+1814)
M=np.array([[3.,4.],[2.,3.]])
J=np.array([[0.,1.],[-1.,0.]])
l=3+2*np.sqrt(2); S=(l*np.eye(2)-M)/(l-1/l)
amp=.012
def H(x):
 y=x.copy();y[...,0]+=amp*np.sin(2*np.pi*x[...,1]);return y
def Hi(x):
 y=x.copy();y[...,0]-=amp*np.sin(2*np.pi*x[...,1]);return y
def DH(x):
 d=np.broadcast_to(np.eye(2),x.shape[:-1]+(2,2)).copy();d[...,0,1]=amp*2*np.pi*np.cos(2*np.pi*x[...,1]);return d
def F(x,d):return Hi(H(x)@np.linalg.matrix_power(M,d).T)
def DF(x,d):return np.linalg.inv(DH(F(x,d)))@np.linalg.matrix_power(M,d)@DH(x)
def K(x):
 P=np.linalg.inv(DH(x))@S@DH(x);q=P@J;return (q+np.swapaxes(q,-1,-2))/2
def chirp(x,xi):return np.exp(-1j*np.pi*np.einsum('...i,...ij,...j->...',xi,K(x),xi))
counts={'tensor':0,'cotangent':0,'adverse_wrong_side':0,'Fourier_commutator':0,'bare_exact':0}
maxerr={'tensor':0.,'cotangent':0.,'commutator_over_h':0.,'wrong_side_min':100.}
x=rng.random((64,2));xi=rng.normal(size=(64,2))
for d in (-4,-3,-2,-1,0,1,2,3,4):
 a=DF(x,d);qd=K(F(x,d));q=a@K(x)@np.swapaxes(a,-1,-2)
 er=np.max(abs(q-qd));maxerr['tensor']=max(maxerr['tensor'],float(er));counts['tensor']+=len(x)
 if er>2e-8:raise RuntimeError(('tensor',d,er))
 xp=np.einsum('...ij,...j->...i',np.swapaxes(np.linalg.inv(a),-1,-2),xi)
 err=np.max(abs(np.einsum('...i,...ij,...j->...',xp,qd,xp)-np.einsum('...i,...ij,...j->...',xi,K(x),xi)))
 if err>3e-7:raise RuntimeError(('cot',d,err))
 maxerr['cotangent']=max(maxerr['cotangent'],float(err));counts['cotangent']+=len(x)
 if abs(d)==1:
  wrong=np.einsum('...ij,...j->...i',a,xi)
  e=np.max(abs(np.einsum('...i,...ij,...j->...',wrong,qd,wrong)-np.einsum('...i,...ij,...j->...',xi,K(x),xi)))
  if e<.01:raise RuntimeError('wrong side not adverse')
  maxerr['wrong_side_min']=min(maxerr['wrong_side_min'],float(e));counts['adverse_wrong_side']+=1
# Exact Fourier synthesis on a smooth nonlinear area-preserving conjugate; finite model, not native estimate.
G=256;z=np.arange(G)/G;grid=np.stack(np.meshgrid(z,z,indexing='ij'),axis=-1)
freq=np.fft.fftfreq(G)*G;fs=np.stack(np.meshgrid(freq,freq,indexing='ij'),axis=-1).reshape(-1,2)
pts=rng.random((32,2));errs=[]
for d in (-1,1):
 for h in (1/8,1/16,1/32):
  k=np.round(np.array([.25,.25])/h).astype(int)
  fg=np.exp(2j*np.pi*(F(grid,d)@k));co=np.fft.fft2(fg).reshape(-1)/G**2
  keep=abs(co)>1e-12;f=fs[keep];coef=co[keep]
  # High-index alias tails explicitly checked on a slightly enlarged central square.
  if np.linalg.norm(co[(abs(fs)>G/2-12).any(axis=1)])>1e-10:raise RuntimeError('finite alias cap')
  q=K(pts);v=h*f
  appl=np.exp(2j*np.pi*pts@f.T-1j*np.pi*np.einsum('fi,pij,fj->pf',v,q,v))@coef
  target=np.exp(2j*np.pi*F(pts,d)@k)*chirp(F(pts,d),np.broadcast_to(h*k,pts.shape))
  err=np.linalg.norm(appl-target)/np.sqrt(len(pts))
  if err>3*h:raise RuntimeError(('finite commutator',d,h,err))
  maxerr['commutator_over_h']=max(maxerr['commutator_over_h'],float(err/h));counts['Fourier_commutator']+=len(pts)
  # Bare constant chirp invariant under exact linear pullback.
  K0=(S@J+(S@J).T)/2;ap=np.linalg.matrix_power(M,d).T@(h*k)
  if abs(ap@K0@ap-(h*k)@K0@(h*k))>1e-12:raise RuntimeError('bare invariance')
  counts['bare_exact']+=1
print(json.dumps({'counts':counts,'max_error':maxerr},sort_keys=True))
