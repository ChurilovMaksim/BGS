import json, numpy as np
rng=np.random.default_rng(20270102)
maxratio=0.; cases=0; matrix_cases=0; worst_rms=0.
for N in (17,31,65,129,257):
 m=np.arange(1,2*N+1); w=16*np.maximum(1-4*np.abs(m/N-1.5),0)**2
 for typ in range(5):
  for _ in range(8):
   if typ==0: x=np.arange(N,dtype=float)
   elif typ==1: x=rng.uniform(0,N,N)
   elif typ==2: x=np.repeat(np.arange((N+4)//5,dtype=float)*4.7,5)[:N]
   elif typ==3: x=np.full(N,0.2)+rng.uniform(0,0.1,N)
   else: x=np.linspace(0,N/8,N)
   x%=N; x.sort(); ext=np.r_[x,x+N]; M=max(np.searchsorted(ext,x+1)-np.arange(N))
   y=(x+rng.uniform(-1/N,1/N,N))%N; a=rng.uniform(-1/N,1/N,N)
   p=np.exp(2j*np.pi*m[:,None]*x/N).sum(axis=1)
   q=np.exp(m[:,None]*(2j*np.pi*y-a)/N).sum(axis=1)
   v=(w*abs(p)**2).sum()/N**2; vq=(w*abs(q)**2).sum()/N**2
   ratio=abs(vq-v)*N/M
   if not np.isfinite(ratio) or ratio>2e4: raise RuntimeError((N,typ,ratio))
   maxratio=max(maxratio,float(ratio)); cases+=1
for N in (9,17,31):
 m=np.arange(1,2*N+1); w=16*np.maximum(1-4*np.abs(m/N-1.5),0)**2
 for _ in range(8):
  x=rng.uniform(0,N,N); U=np.diag(np.exp(2j*np.pi*x/N)); E=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)); E*=N**-2/np.linalg.norm(E,2); B=U+E
  be=np.linalg.eigvals(B); p=np.exp(2j*np.pi*m[:,None]*x/N).sum(axis=1); q=(be[None,:]**m[:,None]).sum(axis=1)
  xs=np.sort(x); ext=np.r_[xs,xs+N]; M=max(np.searchsorted(ext,xs+1)-np.arange(N)); ratio=abs((w*(abs(q)**2-abs(p)**2)).sum()/N**2)*N/M
  if not np.isfinite(ratio) or ratio>2e4: raise RuntimeError(ratio)
  maxratio=max(maxratio,float(ratio)); matrix_cases+=1
print(json.dumps({'spectral_cases':cases,'nonnormal_matrix_cases':matrix_cases,'max_scaled_difference':maxratio},sort_keys=True))
