import numpy as np,json
rng=np.random.default_rng(20270102)
checks=dict(clock_real=0,clock_complex=0,clock_mean=0,random_real=0,random_complex=0,cluster_mean=0)
err=dict(clock_last=0.,cluster_last=0.)
s=.7
def eval_clock(N,d):
 # d distinct roots, each N/d-fold. Use common phase on the d-grid.
 a=np.log(N)**-.4;r=a*N;u=np.exp(-s/r)
 dp=1-a+a/u;dm=1-a+a*u;dt=1/dp
 M=u**r*dp**N
 t=np.linspace(0,2*np.pi,32769,endpoint=False);z=np.exp(1j*t)
 # phase normalized at 0, log branch from convergent power series
 mult=N/d
 logO=np.log(M)+mult*(np.log(1-dt**d*z)-np.log(1-dm**d*z))
 radial=np.exp(-s*d/N)
 H=(1+radial*z)/(1-radial*z)
 target=s*s*(1-a)/2*H
 realerr=float(np.mean(abs((r*logO).real-target.real)))
 complexerr=float(np.mean(abs(r*logO-target)))
 meanerr=abs(float(np.mean((r*logO).real))-s*s*(1-a)/2)
 return realerr,complexerr,meanerr
for n in (256,1024,4096,16384,65536,262144):
 e,c,m=eval_clock(n,n)
 if c>100/n or m>100/n:raise RuntimeError(('clock',n,e,c,m))
 checks['clock_real']+=1;checks['clock_complex']+=1;checks['clock_mean']+=1
 err['clock_last']=c
for rep in range(10):
 n=4096;a=np.log(n)**-.4;r=a*n;u=np.exp(-s/r);dp=1-a+a/u;dm=1-a+a*u;dt=1/dp
 ph=rng.uniform(0,2*np.pi,n);theta=rng.uniform(0,2*np.pi,64)
 logO=r*np.log(u**r*dp**n)+r*np.sum(np.log(1-dt*np.exp(1j*(ph[None,:]+theta[:,None])))-np.log(1-dm*np.exp(1j*(ph[None,:]+theta[:,None]))),axis=1)
 z=np.exp(-s/n+1j*(ph[None,:]+theta[:,None]));H=np.mean((1+z)/(1-z),axis=1)
 target=s*s*(1-a)/2*H
 if np.mean(abs(logO-target))>.01:raise RuntimeError('random complex')
 checks['random_real']+=len(theta);checks['random_complex']+=len(theta)
# cluster phase averaged integral needs fine quadrature relative d/N; N/d <=1024.
for d in (4,8,16,32):
 n=d*d
 e,c,m=eval_clock(n,d)
 if m>100/n:raise RuntimeError(('cluster mean',n,d,m))
 checks['cluster_mean']+=1
 err['cluster_last']=c
print(json.dumps({'checks':checks,'max_error':{k:round(v,12) for k,v in err.items()}},sort_keys=True))
