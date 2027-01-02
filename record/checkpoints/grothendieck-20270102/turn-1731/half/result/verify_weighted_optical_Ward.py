import numpy as np, json
rng=np.random.default_rng(34953)
out=[]
for n in [3,9,25]:
 th=np.linspace(.00013,2*np.pi+.00013,16384,endpoint=False)
 for kind in ('clock','cluster','random'):
  ang=2*np.pi*np.arange(n)/n if kind=='clock' else np.zeros(n) if kind=='cluster' else rng.uniform(0,2*np.pi,n)
  Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); X=(Z+Z.conj().T)/2
  X-=np.eye(n)*np.trace(X)/n;X/=np.linalg.norm(X,2)
  b,c=.51,1.31
  rb=np.exp(-b/n+1j*(th[:,None]+ang)); rc=np.exp(-c/n+1j*(th[:,None]+ang))
  lograt=2*(np.log(abs(1-rb))-np.log(abs(1-rc)))
  F=np.exp(b-c+lograt.sum(1));rb=rb/(1-rb);rc=rc/(1-rc);delta=rb-rc
  for eps in [.5,.01,.0001]:
   C=.25*(np.eye(n)+eps*X); r=np.trace(C).real; w=np.diag(C).real/r
   FC=np.exp(b-c+lograt@(n*w))
   rbC=rb@w;rcC=rc@w;dC=rbC-rcC
   scalar=abs(dC)**2+((1+2*rcC)*dC).real
   PbC=1+2*rbC.real;PcC=1+2*rcC.real
   dpbC=-2*((rb*(1+rb))@w).real/n;dpcC=-2*((rc*(1+rc))@w).real/n
   screened=np.mean(FC*(PbC**2-PcC**2+dpbC-3*dpcC))/4
   orig=np.mean(FC*scalar)
   er=abs(orig-screened)
   assert er<1e-10
   H=abs(C)**2
   swap=(np.sum((delta@H)*delta.conj(),axis=1).real+2*np.sum((rc@H)*delta,axis=1).real+(delta@np.diag(C@C).real).real)/r**2
   globald=delta.mean(1);globalc=rc.mean(1)
   globalscalar=abs(globald)**2+((1+2*globalc)*globald).real
   globalswap=np.mean(abs(delta)**2+((1+2*rc)*delta).real,axis=1)/n
   diff=abs(np.mean(FC*(scalar+swap))-np.mean(F*(globalscalar+globalswap)))
   out.append(dict(n=n,kind=kind,relative_defect=eps,local_scalar_ibp_error=float(er),total_ward_difference=float(diff)))
   if eps==.0001: assert diff<1e-4
print(json.dumps(out,indent=2))
