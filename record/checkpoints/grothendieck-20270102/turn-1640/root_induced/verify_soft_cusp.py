import numpy as np,json
rng=np.random.default_rng(20270102)
counts=dict(block_loss=0,soft_boundary_cusp=0,weighted_comparator=0)
worst=0.
for n in (3,5,8,12):
 for rep in range(10):
  # Randomly rotate an exactly observed cyclic-shift colligation and spectral plateau.
  U=np.roll(np.eye(n,dtype=complex),1,axis=0)
  c=rng.uniform(.01,.99,n);c[0]=.5
  P=(c>=.25)&(c<=.75)
  C=np.diag(c);R=np.diag(np.sqrt(c));B=np.diag(P.astype(float));I=np.eye(n)
  J=n
  for phase in np.linspace(-np.pi,np.pi,13):
   for rad in (.2,.7,1):
    w=rad*np.exp(1j*phase);p=1-abs(w)**2+abs(1-w)**2
    D=I-C+w*C;G=D@U;W=(I-B)@G
    if np.linalg.norm(np.linalg.matrix_power(W,J),2)>1e-10:raise RuntimeError('hard')
    GJ=np.linalg.matrix_power(G,J);loss=1-np.linalg.norm(GJ,2)**2
    # Uniform scalar bound from proof can use c=3/16 and 1/4 target; use weak numerical c.
    if loss+1e-9 < .001*p:raise RuntimeError('soft gap')
    counts['block_loss']+=1
    v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v)
    u=rng.normal(size=n)+1j*rng.normal(size=n);u/=np.linalg.norm(u)
    fj=[np.linalg.matrix_power(G,j+1)@v for j in range(J)]
    bj=[np.linalg.matrix_power(W.conj().T,J-1-j)@u for j in range(J)]
    prod=np.sqrt(sum(np.vdot(x,B@x).real for x in fj)*sum(np.vdot(x,B@x).real for x in bj))
    rhs=abs(np.vdot(u,(GJ-np.linalg.matrix_power(W,J))@v))
    if rhs>prod+1e-8:raise RuntimeError('two-sided')
    counts['weighted_comparator']+=1
  for theta in rng.uniform(0,2*np.pi,20):
   z=np.exp(1j*theta);S=z*R@U@np.linalg.solve(I-z*(I-C)@U,R)
   ev=np.linalg.eigvals(S)
   for lam in ev:
    gap=1-abs(lam);rhs=.0001*np.sin(np.angle(lam)/2)**2/J
    if gap+1e-9<rhs:raise RuntimeError('cusp')
    counts['soft_boundary_cusp']+=1
print(json.dumps(counts,sort_keys=True))
