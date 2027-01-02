import json, numpy as np
rng=np.random.default_rng(20270102)
counts={'halo':0,'spectral':0,'gaussian':0}; errs={k:0. for k in counts}
def check(k,e,tol):
 counts[k]+=1; errs[k]=max(errs[k],float(e));
 if not e<=tol: raise RuntimeError((k,e,tol))
Lmat=np.array([[3.,-4.],[-2.,3.]])
# Numerical adverse surrogate has much larger nonlinear coefficient than native.
def orbit_forced(X,v):
 m=len(X); k=np.arange(m); z=np.exp(2j*np.pi*k/m)
 mat=z[:,None,None]*np.eye(2)[None,:,:]-Lmat
 def G(a): return np.fft.ifft(np.linalg.solve(mat,np.fft.fft(a,axis=0)[...,None])[...,0],axis=0).real
 w=np.zeros_like(X); src=np.zeros_like(X); src[-1]=-v
 for j in range(25):
  inc=.002*(np.sin(2*np.pi*(X+w))-np.sin(2*np.pi*X))
  w=G(inc+src)
 return w
for m in (80,128,192):
 X=rng.uniform(size=(m,2));v=np.array([.02,-.013]);ref=orbit_forced(X,v)
 for h in (3,5,8):
  Y=np.zeros((4*m,2));Y[:h]=X[:h];Y[-h:]=X[-h:]
  halo=orbit_forced(Y,v)
  e=np.linalg.norm(ref[:h//2]-halo[:h//2])+np.linalg.norm(ref[-h//2:]-halo[-h//2:])
  check('halo',e, .1*np.exp(-h/3))
for n in (7,17,43):
 th=rng.uniform(-np.pi,np.pi,n); U=np.diag(np.exp(1j*th))
 for h in (0,3,7):
  B=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); D=B@np.diag(np.exp(-1j*h*th))
  for m in (h,2*h+3,4*n+2):
   x=np.trace(B@np.diag(np.exp(1j*(m-h)*th))); y=np.sum(np.diag(D)*np.exp(1j*m*th));check('spectral',abs(x-y),1e-10)
  tv=np.sum(abs(np.diag(D))); norm=np.sum(np.linalg.svd(D,compute_uv=False));check('spectral',max(tv-norm,0),1e-10)
# Gaussian derivative coefficient comparison and rescaled supremum in center frame.
for N in (1009,10007,100003):
 for gam in (.12,.22,.38):
  delta=N**-gam; k=np.arange(-int(np.sqrt(N)*3),int(np.sqrt(N)*3)+1); F=delta**2*np.exp(-delta**2*k*k)
  val=np.max(N*np.abs(F)*k*k/N*np.exp(abs(k)/np.sqrt(N)))
  check('gaussian',val,10.)
  for b in (0,1,2,3):
   t=(delta*np.sqrt(N))**-1
   val=np.max(abs(F)*(abs(k)/np.sqrt(N))**b)/max(delta**2*t**b,1e-100)
   check('gaussian',val,4.)
print(json.dumps({'counts':counts,'max_errors':errs},sort_keys=True))
