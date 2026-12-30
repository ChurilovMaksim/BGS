import numpy as np,itertools,json
from pathlib import Path
rng=np.random.default_rng(1081)
checks=[]
for N,p in [(5,2),(7,3),(9,3)]:
 L=(N-1)//2; sea=np.arange(N); q=np.arange(-180,181); Hden=np.linspace(1.7,2.1,p); hnum=np.linspace(.45,.75,p); shifts=np.linspace(-.015,.02,p); A=np.exp((-Hden+1j*shifts)/N); C=np.exp((-hnum+1j*shifts)/N); D=sum(Hden-hnum)
 theta=2*np.pi*(np.arange(N)+rng.uniform(-.35,.35,N))/N
 roots=np.exp(1j*theta)
 CI=np.linalg.solve(roots[:,None]**sea[None,:],roots[:,None]**q[None,:])
 t=.6/N; E=CI*np.exp(-t*((q[None,:]-L)**2-(sea[:,None]-L)**2)/(2*N))
 ds=np.arange(1,182-N)
 def S(d):
  js=np.arange(max(0,N-d),N)
  return np.sum(E[js,js+d+180])
 Sval=np.array([S(d) for d in ds])
 grid=np.exp(2j*np.pi*np.arange(128)/128)
 for H in [1.4,3.2]:
  lowI={}; Z=grid[:,None]**ds[None,:]; w=np.exp(-H*ds/N)
  for I in itertools.combinations(range(2*p),p):
   ip=[j for j in I if j<p]; im=[j-p for j in I if j>=p]
   a=np.sum(A[:,None]**ds,axis=0)-np.sum(C[ip,None]**ds,axis=0)
   b=-np.sum(np.conj(C[im,None])**ds,axis=0)
   lowI[I]=Z@(Sval*a*w/ds)+np.conj(Z)@(np.conj(Sval)*b*w/ds)
  target=2*np.real(Z@(Sval*w/ds*np.sum(A[:,None]**ds-C[:,None]**ds,axis=0)))
  maxpair=0.
  for I in lowI:
   T=tuple(sorted((j+p)%(2*p) for j in range(2*p) if j not in I))
   maxpair=max(maxpair,float(np.max(abs(lowI[I]+np.conj(lowI[T])-target))))
  assert maxpair<1e-10
  # Independent quadrature of broad Cauchy means in each radial interval.
  gD=np.full(len(grid),D)
  for H_j,h_j,s in zip(Hden,hnum,shifts):
   vv=np.linspace(H+h_j,H+H_j,2001)
   field=1+(2/N)*np.real(Z@(Sval[:,None]*np.exp((-vv[None,:]+1j*s)*ds[:,None]/N)))
   gD-=np.trapezoid(field,vv,axis=1)
  assert np.max(abs(gD-target))<2e-6
  # Direct angular generator check of G C=(1/2) C dh C and rooted integration by parts.
  ww=np.exp(-H/N)*grid[:,None]*roots[None,:]
  CC=np.mean((1+ww)/(1-ww),axis=1)
  dtheta=2j/N*ww/(1-ww)**2
  ddtheta=-2/N*ww*(1+ww)/(1-ww)**3
  dh=-2/N**2*np.sum(ww/(1-ww)**2,axis=1)
  GC=np.sum(ddtheta,axis=1)/(2*N*N)
  for i in range(N):
   for j in range(i+1,N):
    GC+=(dtheta[:,i]-dtheta[:,j])/np.tan((theta[i]-theta[j])/2)/(2*N*N)
  generr=float(np.max(abs(GC-.5*CC*dh)))
  assert generr<1e-10
  X=CC.real; gamma=np.sum(dtheta.real**2,axis=1)/(2*N*N)
  fgen=np.mean(np.exp(-D*X)*(-D*GC.real+D*D*gamma))
  byparts=np.mean(np.exp(-D*X)*(-.5*(D*X+1)*dh.real+D*D*gamma))
  assert abs(fgen-byparts)<2e-9
  # Slow-gradient bound tested per origin with direct root derivatives and arbitrary subset phases.
  slowmax=0.
  for I in lowI:
   ip=[j for j in I if j<p]; im=[j-p for j in I if j>=p]
   aa=np.sum(A[:,None]**ds,axis=0)-np.sum(C[ip,None]**ds,axis=0)
   bb=-np.sum(np.conj(C[im,None])**ds,axis=0)
   # direct derivatives of the LOW logarithm (same weighted trace series)
   Rz=(grid[:,None,None]*roots[None,:,None])**ds[None,None,:]
   deriv=1j*np.sum(Rz*(w*aa)[None,None,:]-np.conj(Rz)*(w*bb)[None,None,:],axis=2)
   ratio=np.max(np.sum(abs(deriv)**2,axis=1)/N**2*H/X)
   slowmax=max(slowmax,float(ratio))
  assert slowmax<20
  checks.append(dict(N=N,p=p,H=H,pair_identity_error=maxpair,quadrature_error=float(np.max(abs(gD-target))),generator_error=generr,parts_error=float(abs(fgen-byparts)),slow_gradient_ratio=slowmax))
# Exact comparator formula and nonconstant slow density, high count N remains simple after tiny grid shifts.
controls=[]
for M,r,Hratio in [(101,101,1.),(101,1001,.1),(301,3001,.01)]:
 N=M*r; H=Hratio*r
 x=np.linspace(0,1,8192,endpoint=False); rr=np.exp(-H/r)
 vals=(1-rr**2)/(1-2*rr*np.cos(2*np.pi*x)+rr**2)
 controls.append(dict(N=N,M=M,r=r,H=H,mean=float(vals.mean()),variance=float(vals.var()),median=float(np.median(vals)),fraction_near_one=float(np.mean(abs(vals-1)<.1))))
 assert abs(vals.mean()-1)<1e-10
 assert vals.var()>.1
out=dict(status='PASS',checks=checks,slow_density_comparators=controls)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
