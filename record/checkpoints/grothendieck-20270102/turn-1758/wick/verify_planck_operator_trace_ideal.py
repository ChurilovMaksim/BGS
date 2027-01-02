import json,numpy as np
counts={'kernel':0,'trace_norm':0,'phase':0}; errs={k:0. for k in counts}
def check(k,e,tol):
 counts[k]+=1;errs[k]=max(errs[k],float(e));
 if not e<=tol: raise RuntimeError((k,e,tol))
for n in (11,23,41,97,151):
 z=np.sqrt(n); J=np.arange(-(n//2),n//2+1); U=J/z
 for chirp in (0.,.5,-1.):
  # b(A,B)=exp(-pi*A^2-pi*(1+i chirp)*B^2), exact partial inverse FT.
  d=1+1j*chirp; Z=np.zeros((n,n),complex); Y=np.zeros_like(Z)
  for aa in range(-int(5*z),int(5*z)+1):
   bb=np.arange(-int(5*z),int(5*z)+1)
   row=np.exp(-np.pi*(aa/z)**2)/n*np.sum(np.exp(-np.pi*d*(bb/z)**2)[None,:]*np.exp(2j*np.pi*(J[:,None]+aa/2)*bb[None,:]/n),axis=1)
   Z[np.arange(n),(np.arange(n)+aa)%n]+=row
  for p in range(-2,3):
   for q in range(-2,3):
    uu=U[:,None]+p*z;vv=U[None,:]+q*z
    Y+=np.exp(-np.pi*(vv-uu)**2-np.pi*((uu+vv)/2)**2/d)/(z*np.sqrt(d))
  check('kernel',np.max(abs(Z-Y)),1e-12)
  check('trace_norm',np.sum(np.linalg.svd(Y,compute_uv=False)),4.)
  # degree-two external Fourier polynomial from derivative in b; compare finite exact derivative kernel.
  D=np.zeros_like(Z); Dref=np.zeros_like(Z)
  for aa in range(-int(5*z),int(5*z)+1):
   bb=np.arange(-int(5*z),int(5*z)+1)
   row=np.exp(-np.pi*(aa/z)**2)/n*np.sum((bb/z)**2*np.exp(-np.pi*d*(bb/z)**2)[None,:]*np.exp(2j*np.pi*(J[:,None]+aa/2)*bb[None,:]/n),axis=1)
   D[np.arange(n),(np.arange(n)+aa)%n]+=row
  for p in range(-2,3):
   for q in range(-2,3):
    uu=U[:,None]+p*z;vv=U[None,:]+q*z;M=(uu+vv)/2
    Dref+=np.exp(-np.pi*(vv-uu)**2-np.pi*M*M/d)/(z*np.sqrt(d))*(1/(2*np.pi*d)-M*M/d**2)
  check('kernel',np.max(abs(D-Dref)),1e-12)
  check('trace_norm',np.sum(np.linalg.svd(Dref,compute_uv=False)),4.)
for n in (3,10,20,50,100):
 # Gaussian moment optimization vs n! at tiny nonlinear chirp coefficient.
 import math
 qlog=n*np.log(1e-12)+n*np.log(8*n/(np.pi*np.e))-math.lgamma(n+1)
 check('phase',max(np.exp(qlog),0),1e-20)
print(json.dumps({'counts':counts,'max_values':errs},sort_keys=True))
