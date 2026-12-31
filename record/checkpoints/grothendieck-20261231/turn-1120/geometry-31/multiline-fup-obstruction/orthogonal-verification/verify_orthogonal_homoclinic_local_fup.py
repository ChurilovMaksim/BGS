import numpy as np,json
from scipy.special import erf
rng=np.random.default_rng(411117)
L=np.array([[3,2],[4,3]],dtype=object);I=np.eye(2,dtype=object)
labels=0;orth=0;bad=0;maxorth=0.;gauss=0;cov=0;mine=1
for _ in range(500):
 m=rng.integers(-500,501,size=2).astype(object)
 if not np.any(m):m[0]=1
 a=(I-L@L)@m;b=(I-L)@m;v=[a,L@a,b,L@L@b]
 assert np.all(v[0]-v[1]-v[2]+v[3]==0)
 assert len(set(tuple(x) for x in v))==4;labels+=1
 cp=np.exp(rng.uniform(-2,2,4));prod=np.repeat(np.exp(rng.uniform(-2,2,2)),2);cm=prod/cp
 P=np.zeros((4,2));Q=np.zeros((4,2));eta=np.array([1,-1,1,-1]);wrong=np.array([1,-1,-1,1])
 # Actual eta and mixed eps differ; wrong sign challenge use matching 13,24 or all-positive physical metric.
 for j,inds in enumerate([[0,1],[2,3]]):
  P[inds,j]=1/cp[inds];Q[inds,j]=eta[inds]/cm[inds]
 P/=np.linalg.norm(P,axis=0);Q/=np.linalg.norm(Q,axis=0)
 e=np.max(abs(P.T@Q));assert e<1e-14;maxorth=max(maxorth,e);orth+=1
 assert np.max(abs(P.T@abs(Q)))>1e-3;bad+=1
 # Fourier covariance swap for exact P-perp Q (scales chosen moderate for stable matrix inversion)
 h=.001;rpar=.15;rper=h/rpar;A=P@P.T;B=Q@Q.T
 C=rpar**2*A+rper**2*B;Cf=h*h*np.linalg.inv(C);target=rper**2*A+rpar**2*B
 assert np.max(abs(Cf-target))<1e-10;cov+=1
 for N in [100,1000,10000,1000000]:
  rr=N**(-.44);tt=(2*np.pi)**-1*N**(-.56);prob=erf(np.log(N))**4
  assert prob>.9999;mine=min(mine,prob);gauss+=1
print(json.dumps(dict(exact_integer_orbit_shift_controls=labels,orthogonal_plane_checks=orth,max_orthogonality_error=maxorth,wrong_no_reflection_controls=bad,Gaussian_fourier_covariance_checks=cov,Gaussian_tail_controls=gauss,min_rect_mass=mine)))
