import json, math
import numpy as np
import scipy.linalg as la
rg=np.random.default_rng(20270102)
# exact circular length of R arc around b outside L arc around a
# in units of radians; radii <=pi/2 in samples.
def interlen(d,r,l):
 return np.maximum(0.,np.minimum(d+r,l)-np.maximum(d-r,-l))
def outside_prob(a,b,R,L,N):
 d=(b[None,:]-a[:,None]+np.pi)%(2*np.pi)-np.pi
 r=R/N;l=L/N
 # arcs at a in [-l,l], b near d; also periodic shifted arcs
 inter=sum(interlen(d+shift,r,l) for shift in (-2*np.pi,0,2*np.pi))
 return (2*r-inter)/(2*np.pi)
num_ma=0; max_ma=0.;num_ov=0;max_ov=0.;num_leak=0;max_leakratio=0.;max_far=0.
for N in (9,17,31,53):
 for kind in ('clock','cluster','repeated'):
  if kind=='clock':th=2*np.pi*np.arange(N)/N
  elif kind=='cluster':th=np.r_[rg.uniform(-.005,.005,N//2),rg.uniform(-np.pi,np.pi,N-N//2)]
  else:th=np.repeat(2*np.pi*np.arange((N+2)//3)/((N+2)//3),3)[:N]
  U=np.diag(np.exp(1j*th));v=rg.normal(size=N)+1j*rg.normal(size=N)
  if kind=='repeated':v[-N//3:]=0
  v=v/np.linalg.norm(v);P=np.outer(v,v.conj());w=np.abs(v)**2
  # exact phase integral of each positive polynomial moment via sufficiently fine roots
  nmax=7;mom=np.zeros(nmax,complex)
  for phi in 2*np.pi*np.arange(32)/32:
   V=(np.eye(N)+(np.exp(1j*phi)-1)*P)@U;u=v.copy()
   for n in range(nmax):u=V@u;mom[n]+=np.vdot(v,u)/32
  err=float(np.max(np.abs(mom)));max_ma=max(max_ma,err);num_ma+=nmax
  if err>2e-12:raise ArithmeticError(('marked spectral averaging',N,kind,err))
  scales=[(1,2),(1,3),(1,4),(2,5),(2,6)]
  accum={s:0. for s in scales};farmax={s:0. for s in scales}
  for phi in 2*np.pi*(np.arange(64)+.5)/64:
   alpha=np.exp(1j*phi)-1;V=(np.eye(N)+alpha*P)@U;T,F=la.schur(V,output='complex');ve=np.diag(T);th2=np.angle(ve);tilde=np.abs(F.conj().T@v)**2
   gap=np.abs(np.exp(1j*th[:,None])-ve[None,:]);actual=np.abs(F)**2;mask=gap>1e-6
   pred=np.zeros_like(actual);pred[mask]=(abs(alpha)**2*w[:,None]*tilde[None,:])[mask]/gap[mask]**2
   err=float(np.max(np.abs(actual[mask]-pred[mask])) if mask.any() else 0)
   max_ov=max(max_ov,err);num_ov+=1
   if err>2e-8:raise ArithmeticError(('overlap',N,kind,phi,err))
   for R,L in scales:
    prob=outside_prob(th,th2,R,L,N)
    if np.min(prob)<-1e-12:raise ArithmeticError('negative measure')
    accum[R,L]+=float(np.sum(actual*prob))/64
    D=np.abs((th2[None,:]-th[:,None]+np.pi)%(2*np.pi)-np.pi)
    farmax[R,L]+=float(np.sum(actual[D>=(L-R)/N]))/64
  for R,L in scales:
   # universal constant chosen safely; actual bounds far below this
   ratio=accum[R,L]/(R/L);max_leakratio=max(max_leakratio,ratio);num_leak+=1
   if ratio>4:raise ArithmeticError(('leakage',N,kind,R,L,ratio))
   max_far=max(max_far,farmax[R,L]/(N/(L-R)))
print(json.dumps(dict(marked_spectral_averaging_moments=num_ma,rank_one_overlap_controls=num_ov,phase_origin_leakage_controls=num_leak,max_marked_moment_error=max_ma,max_overlap_error=max_ov,max_leakage_over_R_over_L=max_leakratio,max_far_over_N_over_gap=max_far),sort_keys=True,indent=2))
