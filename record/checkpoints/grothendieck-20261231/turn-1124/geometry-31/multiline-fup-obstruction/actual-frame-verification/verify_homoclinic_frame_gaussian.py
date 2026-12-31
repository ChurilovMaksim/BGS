import numpy as np,json
rng=np.random.default_rng(411293)
eta=np.diag([1,-1,1,-1]);count=0;bad=0;worst=0.;normalize=0
for _ in range(250):
 cplus=np.exp(rng.uniform(-1,1,4));prod=np.repeat(np.exp(rng.uniform(-1,1,2)),2);cminus=prod/cplus
 V=np.zeros((4,2));W=np.zeros((4,2))
 for j,inds in enumerate([[0,1],[2,3]]):
  V[inds,j]=1/cplus[inds];W[inds,j]=np.diag(eta)[inds]/cminus[inds]
 V/=np.linalg.norm(V,axis=0);W/=np.linalg.norm(W,axis=0);P=V@V.T;Q=W@W.T;assert np.linalg.norm(P+Q-np.eye(4))<1e-14
 for N in [100,10000,10**8,10**12]:
  h=1/(2*np.pi*N);a=N**(-.44);b=h/a;w=N**(-.4);v=h/w;L=N**(-.23)
  Cu=a*a*P+b*b*Q;Cx=b*b*P+a*a*Q;Cs=eta@Cx@eta
  # In actual tangent coords a broad stable frame contributes only small residual u from orientation mismatch.
  th=rng.uniform(-L,L,4);CuNoise=np.diag(v*v+w*w*th*th);CsNoise=np.diag(w*w+v*v*th*th)
  Sf=Cu+CuNoise
  eig=np.linalg.norm(Q@Sf@Q,2);bound=b*b+v*v+w*w*L*L+1e-16
  assert eig<=bound;worst=max(worst,eig/bound);count+=1
  # Reverse frame broad u instead of s. Fourier signs map to Q.
  Sr=Cx+eta@CuNoise@eta
  eig2=np.linalg.norm(P@Sr@P,2);assert eig2<=bound;count+=1
  wrong=np.linalg.norm(Q@(Cu+np.eye(4)*w*w)@Q,2);bad+=wrong>bound*2
  # Normalization of simple block Gaussian convolution in dimension 8 via determinant identity
  G=np.block([[Cu,np.zeros((4,4))],[np.zeros((4,4)),Cs]])
  H=np.block([[CuNoise,np.zeros((4,4))],[np.zeros((4,4)),CsNoise]])
  total=G+H
  assert np.linalg.eigvalsh(total).min()>0
  normalize+=1
print(json.dumps(dict(projected_covariance_checks=count,wrong_broad_transverse_controls=int(bad),max_covariance_bound_ratio=worst,positive_gaussian_convolutions=normalize)))
