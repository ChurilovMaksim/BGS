import numpy as np, math,json
rng=np.random.default_rng(411)
mx=0.; cases=0;ener=0;maxrel=0.
for N in (2,4,8):
 for reps in range(6):
  U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
  V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
  e=(rng.random(N) if reps<3 else (np.arange(N)<max(1,N//2)).astype(float) if reps<5 else 1e-4*rng.random(N))
  E=(V*e)@V.conj().T;Q=np.eye(N)-E;Es=(V*np.sqrt(e))@V.conj().T; D=(V*np.sqrt(e*(2-e)))@V.conj().T; Qp=(V/np.sqrt(2-e))@V.conj().T
  W=np.block([[-Q,D@U],[D,Q@U]])
  assert np.linalg.norm(W.conj().T@W-np.eye(2*N))<1e-11
  for z in (.1+.2j,-.8j,.98*np.exp(.3j)):
   Z=np.linalg.inv(np.eye(N)-z*Q@U)
   S=-Q+z*D@U@Z@D;R=z*Es@U@Z@Es
   err=max(np.linalg.norm(R-Qp@(S+Q)@Qp),abs(np.linalg.det(np.eye(N)-z*U)-np.linalg.det(np.eye(N)-z*Q@U)*np.linalg.det(np.eye(N)-R)))
   assert err<1e-10 and np.linalg.norm(S,2)<=1+1e-11 and np.linalg.norm(R,2)<=abs(z)+1e-11
   mx=max(mx,err);cases+=1
  X=Es.copy();Y=np.zeros((N,N),complex)
  for m in range(1,151):
   B=Es@U@X;Y+=B.conj().T@B;X=Q@U@X
  assert np.linalg.eigvalsh(E-Y).min()>-1e-11
  # trace Hardy energy via eigenvalues (not normality), partial sum only
  a=np.linalg.eigvals(U);b=np.linalg.eigvals(Q@U);a0=a.copy();b0=b.copy();energy=0.
  for m in range(1,3001):
   energy+=abs(a0.sum()-b0.sum())**2/m**2;a0*=a;b0*=b
  bound=4*math.log(2)*np.sqrt(e).sum()**2
  assert energy<=bound+1e-10
  maxrel=max(maxrel,energy/bound);ener+=1
# sharp order in tiny scalar attenuation; integral lower/upper finite tail estimates
scalar=[]
for e in (.1,.01,.001,.0001):
 m=np.arange(1,math.ceil(100/e)); val=np.sum((1-(1-e)**m)**2/m**2)
 assert .6*e<val<4*math.log(2)*e
 scalar.append([e,float(val/e)])
# direct continuous-frame aperture quadratures on moving Planck rectangles, no asymptotic threshold claim
charts=[]
for N in (31,61,121,241):
 for R in (1,2):
  q0=.97;p0=.81;M=24; side=R/np.sqrt(N); grid=(np.arange(M)+.5)/M*side-side/2
  q,p=np.meshgrid(q0+grid,p0+grid);q=q.reshape(-1,1);p=p.reshape(-1,1); j=np.arange(N)/N
  v=np.zeros((len(q),N),complex)
  for mm in range(-2,3):
   y=j-q-mm;v+=np.exp(-np.pi*N*y*y+2j*np.pi*N*p*y)
  v*=(2/N)**.25;J=np.sqrt(N)*side/M*v.conj()
  nuc=np.linalg.svd(J,compute_uv=False).sum();hs=np.linalg.norm(J)
  assert nuc<10*R*R and hs<2*R
  charts.append([N,R,float(nuc),float(hs)])
out=dict(return_cases=cases,energy_cases=ener,max_algebra_error=float(mx),max_energy_bound_ratio=float(maxrel),scalar=scalar,coherent_charts=charts,pass_all=True)
print(json.dumps({k:v for k,v in out.items() if k not in ('scalar','coherent_charts')},indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')
