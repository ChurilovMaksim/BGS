import numpy as np, math,json
R=np.random.default_rng(515)
counts={'schur_ratio':0,'winding':0,'inner_floor':0,'radial_shift':0,'projection_cross':0}
def require(c):
 if not c:raise RuntimeError('failed')
for n in [3,5,7]:
 for r in range(1,n):
  for _ in range(4):
   U=np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]
   A=U[r:,r:];B=U[r:,:r];C=U[:r,r:];D=U[:r,:r]
   u=math.exp(-.6/r);P=np.diag([1]*r+[0]*(n-r));Q=np.eye(n)-P;K=(Q+u*P)@U
   prior=None
   for theta in np.linspace(0,2*np.pi,17,endpoint=False):
    z=np.exp(1j*theta);V=z*D+z*z*C@np.linalg.solve(np.eye(n-r)-z*A,B)
    W=np.conj(np.linalg.det(np.eye(n-r)-z*A))/np.linalg.det(np.eye(n-r)-z*A)
    phase=np.linalg.det(V)/(z**n*W)
    if prior is None:prior=phase
    require(abs(phase-prior)<1e-8 and abs(abs(phase)-1)<1e-8)
    F=np.linalg.det(u*np.eye(r)-V)/np.linalg.det(np.eye(r)-u*V)
    G=np.conj(np.linalg.det(np.eye(r)-u*V))/np.linalg.det(np.eye(r)-u*V)
    require(abs(F-(-1)**r*np.linalg.det(V)*G)<1e-8)
    direct=u**r*np.linalg.det(np.eye(n)-z*(Q+P/u)@U)/np.linalg.det(np.eye(n)-z*K)
    require(abs(F-direct)<1e-8 and abs(abs(F)-1)<1e-8);counts['schur_ratio']+=1
   # quadrature of |W'|² and Tr A^m squares, no finite discrepancy claim.
   theta=np.linspace(0,2*np.pi,16384,endpoint=False);lam=np.linalg.eigvals(A)
   z=np.exp(1j*theta)[:,None];deriv=2*np.real(np.sum(z*lam/(1-z*lam),axis=1));lhs=np.mean(deriv**2)
   mm=np.arange(1,12000)[:,None];rhs=2*np.sum(abs(np.sum(lam**mm,axis=1))**2)
   require(abs(lhs-rhs)<1e-5*max(1,rhs));counts['winding']+=1
   lam=np.linalg.eigvals(K);eng=np.sum(abs(np.sum(lam**mm,axis=1))**2)
   require(eng>=n*n*u**(2*r)/(1-u**(2*r))-1e-6);counts['inner_floor']+=1
   Z=np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0];C0=Z.conj().T@P@Z;j=n//2
   require(np.linalg.norm(C0[:j,j:]@C0[j:,:j]-(C0[:j,:j]-C0[:j,:j]@C0[:j,:j]))<1e-10);counts['projection_cross']+=1
# Exact cyclic pattern with p marks per period has damped eigenvalue radial depth s/N.
for b in [3,5,7,9]:
 for p in range(1,b):
  s=.7;n=b;r=p;u=math.exp(-s/r);P=np.diag([1]*p+[0]*(b-p));Q=np.eye(b)-P
  U=np.roll(np.eye(b),1,axis=0);lam=np.linalg.eigvals((Q+u*P)@U)
  require(np.max(abs(-n*np.log(abs(lam))-s))<1e-9);counts['radial_shift']+=1
print(json.dumps(counts,sort_keys=True))
