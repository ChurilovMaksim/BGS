import json,numpy as np,math
rng=np.random.default_rng(20270102);err={'small_jump_exact_drift':0.,'small_jump_bound_violation':0.,'gaussian_KL_bound_violation':0.};checks=0
for N in [3,5,11,31]:
 for _ in range(24):
  U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]; V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);P=np.outer(v,v.conj()); phi=rng.uniform(-.3,.3)
  R=lambda x:np.eye(N)+(np.exp(1j*x)-1)*P
  old=np.linalg.norm(U-V,'fro')**2; diff=(np.linalg.norm(R(phi)@U-V,'fro')**2+np.linalg.norm(R(-phi)@U-V,'fro')**2)/2-old
  ref=-2*(math.cos(phi)-1)*np.trace(V.conj().T@P@U).real
  err['small_jump_exact_drift']=max(err['small_jump_exact_drift'],abs(diff-ref));err['small_jump_bound_violation']=max(err['small_jump_bound_violation'],max(0.,abs(diff)-2*(1-math.cos(phi))));checks+=2
  r=1+rng.uniform(-.05,.05,N);r*=N/r.sum();KL=np.sum(r-np.log(r)-1);bound=np.sum((r-1)**2);err['gaussian_KL_bound_violation']=max(err['gaussian_KL_bound_violation'],max(0.,KL-bound));checks+=1
assert max(err.values())<1e-10
print(json.dumps({'scope':'finite exact symmetric rank-one HS drift and diagonal Gaussian KL bounds','checks':checks,'max_errors':err},indent=2))
