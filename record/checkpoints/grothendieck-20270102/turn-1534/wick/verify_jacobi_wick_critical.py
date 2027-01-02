import numpy as np, math,json
rng=np.random.default_rng(20270102)
nchecks=0;worst=0.
for n in [3,5,8,13,22,32]:
 for rep in range(25):
  r=rng.uniform(5.1,6.1,size=n-1); u=rng.uniform(.9,1.1,size=n);s=rng.uniform(.9,1.1,size=n)
  a=1/(r*u[1:]*s[:-1]-u[:-1]*s[1:]/r)
  # conjugate Green inverse determined by exact decaying boundary
  diag=np.zeros(n);diag[0]=a[0]*r[0]*u[1]/u[0];diag[-1]=a[-1]*r[-1]*s[-2]/s[-1]
  for j in range(1,n-1):diag[j]=a[j]*r[j]*u[j+1]/u[j]+a[j-1]*u[j-1]/(r[j-1]*u[j])
  B=np.diag(diag)+np.diag(-a,1)+np.diag(-a,-1)
  G=np.linalg.inv(B)
  pred=np.zeros_like(G)
  for i in range(n):
   for j in range(i,n):
    pred[i,j]=pred[j,i]=u[i]*s[j]/np.prod(r[i:j]); nchecks+=1
  err=np.max(abs(G-pred));worst=max(worst,err)
  if err>1e-12:raise ValueError((n,err))
# frequency integral estimate and critical exponent algebra
for k in range(2,1000):
 # integral min(1,(1+log(ku))/(ku)) exactly on [0,1]
 val=(1+math.log(k)+.5*math.log(k)**2)/k
 if val>2*(1+math.log(k))**2/k:raise ValueError(k)
 nchecks+=1
print(json.dumps(dict(checks=nchecks,green_max=worst),indent=2))
