import numpy as np, random, json, cmath, math
from pathlib import Path
r=np.random.default_rng(2433); J=np.array([[0.,1.],[-1.,0.]]); counts={'actual_tensor':0,'ordered_cocycles':0,'fresnel':0,'finite_shear':0,'not_same_adjoint':0}
for i in range(250):
 E=r.normal(size=(2,2))
 if abs(np.linalg.det(E))<.2: continue
 if np.linalg.det(E)<0:E[:,0]*=-1
 E/=np.sqrt(np.linalg.det(E)); P=E@np.diag([0.,1.])@np.linalg.inv(E); Q=np.eye(2)-P; K=(P@J+(P@J).T)/2
 assert np.linalg.norm(2*K+J-2*P@J)<1e-10 and np.linalg.norm(2*K-J+2*Q@J)<1e-10
 assert abs(np.linalg.det(K)+.25)<1e-10 and np.linalg.norm((K@(-J))@(K@(-J))-.25*np.eye(2))<1e-10
 u=r.normal(size=2); v=E@u; assert abs(u[0]*u[1]+.25*v@np.linalg.inv(K)@v)<1e-10
 counts['actual_tensor']+=1
 x,y,z=r.normal(size=(3,2)); Bs=P@J; Bu=-Q@J
 assert abs(x@Bs@y-y@Bu@x)<1e-10
 assert abs(x@Bs@y+x@Q@J@y-x@J@y)<1e-10
 assert abs(x@Bs@y+(x+y)@Bs@z-y@Bs@z-x@Bs@(y+z))<1e-10
 assert abs(-x@Bs@y-y@Q@J@x)<1e-10
 counts['ordered_cocycles']+=1
 N=41; k=r.normal(size=2); B=np.linalg.inv(K)/2
 # Positive-real Gaussian regularization, small eps, principal scalar roots per real eigendirection.
 eig,O=np.linalg.eigh(B); u=O.T@k; eps=1e-10
 got=np.prod((eps-1j*N*eig)**-.5)*np.exp(-np.pi*np.sum(u*u/(eps-1j*N*eig)))
 ex=np.exp(-2j*np.pi*k@K@k/N)/N
 assert abs(got-ex)<1e-8
 counts['fresnel']+=1
for N in (3,5,7,9,15,41):
 iv=pow(2,-1,N)
 for c in range(N):
  for d in range(N):
   got=sum(cmath.exp(2j*np.pi*((-2*a*b+a*d-b*c)%N)/N) for a in range(N) for b in range(N))/N
   exp=cmath.exp(2j*np.pi*((-iv*c*d)%N)/N)
   assert abs(got-exp)<1e-9
   counts['finite_shear']+=1
 # T differs from twirl and is not equal to adjoint, even for one nonzero label.
 assert abs(cmath.exp(2j*np.pi*(-iv%N)/N)-cmath.exp(2j*np.pi*(iv%N)/N))>1e-5
 counts['not_same_adjoint']+=1
out=dict(status='PASS',checks=counts,total=sum(counts.values()))
Path(__file__).with_name('stable_chirp_ordered_split_shear_finite.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
