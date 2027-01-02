import numpy as np,json
rng=np.random.default_rng(20270102)
counts=dict(soft_det=0,exact_log_cayley=0,uniform_log_defect=0,inner_zeros=0,clock_outer=0,clock_parameter=0)
err=dict(det=0.,log=0.,defect_ratio=0.,clock_last=0.)
def haar(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z)
 return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
for n in (3,5,8,12,16):
 for rep in range(6):
  U=haar(n);W=haar(n);d=rng.uniform(.05,.95,n)
  C=W@np.diag(d)@W.conj().T;P=W@np.diag(np.sqrt(d))@W.conj().T
  I=np.eye(n);r=float(np.trace(C).real);a=r/n;s=.3;u=np.exp(-s/r);h=(1-u)/(1+u)
  Dplus=I-C+C/u;Dminus=I-C+u*C;A=(I-C)@U
  invZ=np.linalg.eigvals(np.linalg.inv(Dplus@U))
  if max(abs(invZ))>=1.:raise RuntimeError('inner zeros')
  counts['inner_zeros']+=n
  for th in rng.uniform(.0,2*np.pi,18):
   z=np.exp(-1j*th)
   S=z*P@U@np.linalg.solve(I-z*A,P)
   F=u**(r-n)*np.linalg.det(u*I-S)/np.linalg.det(I-u*S)
   F2=u**r*np.linalg.det(I-z*Dplus@U)/np.linalg.det(I-z*Dminus@U)
   de=abs(F-F2);err['det']=max(err['det'],float(de));counts['soft_det']+=1
   if de>1e-8*max(1,abs(F2)):raise RuntimeError('det')
   K=I-C+P@(I+z*U)@np.linalg.solve(I-z*U,P)
   ev=np.linalg.eigvals(K);x=ev.real;y=ev.imag
   if min(x)<-1e-7 or max(x)>1+1e-7:raise RuntimeError('ReK')
   exact=(r-n)*np.log(u)-np.sum(np.arctanh(2*h*x/(1+h*h*(x*x+y*y))))
   lg=np.log(abs(F))
   er=abs(exact-lg);err['log']=max(err['log'],float(er));counts['exact_log_cayley']+=1
   if er>1e-7:raise RuntimeError('log')
   approx=2*h*np.sum(x*h*h*y*y/(1+h*h*y*y))
   ratio=abs(lg-approx)/(n*h**3)
   err['defect_ratio']=max(err['defect_ratio'],float(ratio));counts['uniform_log_defect']+=1
   if ratio>10.:raise RuntimeError('defect')
# scalar aperture clock: exact outer discrepancy shrinking.
t=np.linspace(0,2*np.pi,4001,endpoint=False);z=np.exp(1j*t)
for n in (128,512,2048,8192,32768,131072):
 a=np.log(n)**-.4;r=n*a;s=.7;u=np.exp(-s/r)
 dp=1-a+a/u;dm=1-a+a*u;c=dp**(-n);dmn=dm**n
 F=u**r*dp**n*(c-z)/(1-dmn*z)
 B=(c-z)/(1-c*z)
 l2=np.mean(abs(F-B)**2)
 if l2>30*(1/r)**2:raise RuntimeError('clock inner')
 if abs(c-np.exp(-s))>4/r:raise RuntimeError('clock parameter')
 counts['clock_outer']+=1;counts['clock_parameter']+=1
 err['clock_last']=float(l2)
print(json.dumps({'counts':counts,'max_error':{k:round(v,12) for k,v in err.items()}},sort_keys=True))
