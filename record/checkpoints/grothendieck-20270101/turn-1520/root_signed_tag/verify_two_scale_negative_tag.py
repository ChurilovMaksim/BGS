import json, numpy as np, math
# Explicit finite controls, not proofs of chart asymptotics. Midpoint discretization
# of the full Gram squared cross-cell integral, and exact finite proxy vertex Bass.
out=[]
for D in (16,32,64,128,256):
 p=D**(-.2);M=int(round(D**.6));L=8*D;mf=max(10000,D*64)
 x=(np.arange(L)+.5)/L;d=x[:,None]-x[None,:]; K=D*np.sinc(D*d)
 off=(np.floor(x*M)[:,None]!=np.floor(x*M)[None,:])
 h2=float(np.sum(K[off]**2)/L**2)
 assert h2<=20*M*math.log(2+D)
 alpha=math.sqrt(p)
 km=alpha*K*np.sinc(D*d*alpha/mf)/np.sinc(D*d/mf)
 err=float(np.linalg.norm(km-alpha*K)/L)
 assert err<=20*D*D/mf
 out.append({'D':D,'M':M,'off_HS_squared':h2,'M_logD':M*math.log(2+D),'mask_HS_error':err})
# Direct finite unitary block rank-one proxy, weighted coefficient identity.
# For a unitary with fine rank-one cells, E_j vertex matrices have exact simple
# form because all |F_ab|^2=1/D; a Fourier matrix gives exact equality up to finite corrections.
proxy=[]
for D in (8,16,32,64,128,256,512,1024):
 p=D**(-.2); # weighted unitary: A^2=p I; D_v=p I, rho²=p/D.
 # scalar vertex eigenvalues (1 - s A + s² D_v + ...)
 # from summing geometric series exact M_vertex=(I-sA+s² (p-rho²)I)/(1-s² rho²)
 # check: T(I+sJ)^-1 S=(A-s D_v)/(1-s² rho²)
 # determinant vertex =[(1+s²(p-rho²))²-s²p]^D/(1-s²rho²)^(2D)
 # edge det=(1-s²rho²)^(D²), so total log in t=s².
 q=p/D;a=2*(p-q)-p;b=(p-q)**2
 # coefficients of log(1+a t+b t²), exact recurrence
 lc=[0.0]*6
 for k in range(1,6):
  rhs=a if k==1 else 2*b if k==2 else 0.
  if k>=2: rhs-=a*(k-1)*lc[k-1]
  if k>=3: rhs-=b*(k-2)*lc[k-2]
  lc[k]=rhs/k
 z5=-5*(D*lc[5]-(D*D-2*D)*q**5/5)
 proxy.append({'D':D,'p':p,'Z5':z5,'normalized_Z5':z5/(p**5*D)})
assert proxy[-1]['normalized_Z5']<-.9 and abs(proxy[-1]['normalized_Z5']+1)<.1
# exact one-tag Beta factor sign and endpoint scale
u=np.linspace(0,1,1001);factor=(1-u)**5+u**5
assert factor.min()>=1/16-1e-14 and factor.max()<=1
print(json.dumps({'status':'PASS','coarse_mask':out,'unitary_fine_proxy':proxy,'tag_factor_min':float(factor.min())},sort_keys=True))
