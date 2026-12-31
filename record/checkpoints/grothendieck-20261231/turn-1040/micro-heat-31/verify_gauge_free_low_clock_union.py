import numpy as np,json
rng=np.random.default_rng(216)
union=0; kernels=0; wrong=0; bounds=0
for _ in range(1200):
    N=int(rng.integers(2,500))
    a,b=sorted(rng.uniform(.1,2.4,2))
    L=float(rng.uniform(.05,16))
    n=int(rng.integers(1,4*N)); M=n+int(rng.integers(1,N))
    x=np.exp(-2*b/N);y=np.exp(-2*a/N)
    Q=lambda j: np.exp(-2*L*j/N)
    wedge=lambda u,v: np.exp(-2*(v*M+u*n)/N)-np.exp(-2*(u*M+v*n)/N)
    summed=wedge(a+L,b)+wedge(a,b+L)-wedge(a+L,b+L)
    ref=wedge(a,b)*(Q(M)+Q(n)-Q(M)*Q(n))
    assert np.isclose(summed,ref,rtol=1e-10,atol=2e-15)
    wrong+=not np.isclose(summed,wedge(a,b)*(Q(M)+Q(n)),rtol=1e-8,atol=1e-12)
    union+=1
for N in [2,3,7,41,401,10001]:
  for _ in range(300):
    h=float(np.exp(rng.uniform(-2,4))*N**0.2)
    H=h*(1+np.exp(rng.uniform(-4,7)))
    # Stable r-s and 1-r²; when extreme radii vanish, exact inequality remains.
    r,s=np.exp(-h/N),np.exp(-H/N)
    theta=rng.uniform(-np.pi,np.pi,19)
    theta[0]=0.;theta[1]=0. # repeated labels
    u=np.exp(1j*theta)
    w=rng.dirichlet(np.ones(len(theta)))
    bh=(1-r*r)/np.abs(1-r*u)**2
    bH=(1-s*s)/np.abs(1-s*u)**2
    delta=2*(r-s)*u/((1-r*u)*(1-s*u))
    beta=4*(r-s)**2/((1-r*r)*(1-s*s))
    if beta>1e-26:
      assert np.allclose(abs(delta)**2,beta*bh*bH,rtol=1e-10,atol=1e-20)
    assert beta<=H/h*(1+1e-12)
    assert abs(w@delta)**2<=beta*(w@bh)*(w@bH)+1e-12
    assert (w@bh)<=(H/h)*(w@bH)*(1+1e-10)
    kernels+=1
    if H/h<=2:
      assert abs(w@delta)<=(H-h)/h*(w@bH)*(1+1e-9)+1e-15
      bounds+=1
print(json.dumps(dict(union=union,wrong_missing_intersection_rejected=wrong,kernel_cases=kernels,broad_single_cases=bounds,pass_all=True),indent=2))
