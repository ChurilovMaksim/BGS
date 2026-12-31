import numpy as np,json
rng=np.random.default_rng(4111972)
# Pigeonhole bound for difference of two independent sums, finite tests nonuniform sigma.
pairs=0;minratio=10**9
for d in [5,7,11,17,31]:
 for _ in range(50):
  sig=rng.random((d,d))**8;sig/=sig.sum()
  for q1,q2 in [(1,1),(2,3),(3,2),(4,5)]:
   # grid cells rectangular with widths q1 and q2; selected modular difference box
   S=sum(sig[i:i+q1,j:j+q2].sum()**2 for i in range(0,d,q1) for j in range(0,d,q2))
   count=((d+q1-1)//q1)*((d+q2-1)//q2);assert S>=1/count-1e-14
   # direct circular difference convolution
   corr=sum((sig*np.roll(sig,(a,b),axis=(0,1))).sum() for a in range(-(q1-1),q1) for b in range(-(q2-1),q2) if a>-d/2 and a<=d/2 and b>-d/2 and b<=d/2)
   assert corr>=S-1e-13;minratio=min(minratio,corr/S);pairs+=1
# Product conditioning under exact signed-sum preserving translations on finite torus.
rn=0;maxrel=0;bad=0
for d in [7,11,13]:
 for _ in range(30):
  mu=rng.random(d)+.01;mu/=mu.sum();a,b,c,e=np.indices((d,)*4);v=(a+b-c-e)%d
  T=(v<=1)|(v>=d-1);rho=mu[a]*mu[b]*mu[c]*mu[e];Z=rho[T].sum()
  t1,t2,t3=rng.integers(d,size=3);t4=(t1+t2-t3)%d
  shifted=np.roll(rho,(int(t1),int(t2),int(t3),int(t4)),axis=(0,1,2,3));assert np.isclose(shifted[T].sum(),Z)
  ratio=shifted[T]/rho[T];R=(mu[(a-t1)%d]/mu[a])*(mu[(b-t2)%d]/mu[b])*(mu[(c-t3)%d]/mu[c])*(mu[(e-t4)%d]/mu[e]);maxrel=max(maxrel,np.max(abs(ratio/R[T]-1)));assert np.max(abs(ratio/R[T]-1))<1e-12;rn+=1
  # Wrong translation changes condition probability in general
  broken=np.roll(rho,(1,0,0,0),axis=(0,1,2,3));bad+=abs(broken[T].sum()-Z)>1e-7
# Two-sided macro exit from mesoscopic displacement for actual cat.
L=np.array([[3.,2.],[4.,3.]]);Li=np.linalg.inv(L);lam=3+2*np.sqrt(2);r0=.02
exitchecks=0;maxextra=-100
center=lambda x:x-np.rint(x)
for k in range(1,10):
 for _ in range(100):
  v=rng.normal(size=2);v=v/np.max(abs(v))*min(.49,lam**(-k)*rng.uniform(1,5))
  # both signed clocks
  u,w=v.copy(),v.copy();t=0
  while max(np.max(abs(u)),np.max(abs(w)))<r0 and t<=k+6:u=center(L@u);w=center(Li@w);t+=1
  assert t<=k+6;maxextra=max(maxextra,t-k);exitchecks+=1
print(json.dumps(dict(tube_pigeonhole_controls=pairs,min_direct_to_cell_match_ratio=minratio,conditional_RN_controls=rn,max_relative_error=maxrel,wrong_nonpreserving_shift_controls=int(bad),two_sided_exit_controls=exitchecks,max_extra_dates=maxextra)))
