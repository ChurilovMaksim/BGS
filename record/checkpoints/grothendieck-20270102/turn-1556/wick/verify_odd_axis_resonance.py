import numpy as np,math,json
rng=np.random.default_rng(20270102)
n=0;worst=0.;jacmax=0.
delta=.05
# smooth exact symplectic resonant normal form and its true affine axis labels
for H in [1.65,math.log(3+2*math.sqrt(2)),1.9]:
 for kappa in [-.7,-.1,.1,.7]:
  for _ in range(500):
   u=float(rng.choice([-1,1])*10**rng.uniform(-13,math.log10(delta)))
   v=float(rng.choice([-1,1])*10**rng.uniform(-13,math.log10(delta)))
   I=u*v;q=kappa*I/(H+kappa*I); Iqp=kappa*I*H/(H+kappa*I)**2
   Lu=math.log(delta/abs(u));Lv=math.log(delta/abs(v));A=q*Lu;B=q*Lv
   logJ=A+B+math.log1p(-q)+math.log1p(-q+Iqp*(Lu+Lv))
   # two ceiling stops affect coefficient by <= O(1)
   t1=max(0,math.floor(Lu/H));t2=max(0,math.floor(Lv/H))
   U=u*math.exp(A);V=v*math.exp(B);leading=-2*U*V*kappa*(t1+t2)
   err=abs(-logJ-leading)/abs(U*V)
   worst=max(worst,err)
   if err>10:raise ValueError((u,v,err))
   # exact affine label covariance
   up=u*math.exp(H+kappa*I);vp=v*math.exp(-H-kappa*I)
   Up=up*math.exp(q*math.log(delta/abs(up)));Vp=vp*math.exp(q*math.log(delta/abs(vp)))
   if abs(Up/(U*math.exp(H))-1)>1e-12 or abs(Vp/(V*math.exp(-H))-1)>1e-12:raise ValueError('covariance')
   n+=3
# exact finite variable-cubic cocycle derivative for product-invariant model
for _ in range(1000):
 m=int(rng.integers(1,100));r=rng.uniform(5.1,6.1,m);k=rng.uniform(-.7,.7,m);I=float(10**rng.uniform(-14,-4)*rng.choice([-1,1]))
 J=np.eye(2);M=0.
 for kj in k:
  J=(np.eye(2)+kj*I*np.array([[1.,1.],[-1.,-1.]]))@J;M+=kj*I
 err=max(abs(np.ones(2)@J-np.ones(2)));jacmax=max(jacmax,err)
 if err>1e-12 or max(abs(J[0,:]-np.array([1+M,M])))>1e-12:raise ValueError('Euler')
 n+=2
print(json.dumps(dict(checks=n,model_odd_residual_over_I_max=worst,resonant_Euler_sum_max=jacmax),indent=2))
