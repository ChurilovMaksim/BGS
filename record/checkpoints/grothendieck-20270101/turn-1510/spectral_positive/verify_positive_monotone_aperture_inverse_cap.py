import numpy as np,math,json
rng=np.random.default_rng(1403);cases=0;worst=0.;control=[]
for N in (3,6,12):
 for reps in range(6):
  U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
  V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];e=rng.uniform(0,1,N);E=(V*e)@V.conj().T;Es=(V*np.sqrt(e))@V.conj().T
  W=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];f=rng.uniform(0,1,N);F=(W*f)@W.conj().T;Et=Es@F@Es
  Qt=np.eye(N)-Et;Q=np.eye(N)-E
  x,Y=np.linalg.eigh(Qt);Qti=(Y/np.sqrt(x))@Y.conj().T;Er=np.eye(N)-Qti@Q@Qti
  assert np.linalg.eigvalsh(Er).min()>-1e-12 and np.linalg.eigvalsh(Er).max()<1+1e-12 and np.trace(Er).real<=e.sum()+1e-12
  for z in (.3+.2j,.95*np.exp(.7j),.999*np.exp(-.4j)):
   ratio=abs(np.linalg.det(np.eye(N)-z*Qt@U)/np.linalg.det(np.eye(N)-z*Q@U));ref=2**sum(e)
   assert ratio<=ref*(1+1e-10);worst=max(worst,ratio/ref);cases+=1
for N in (20,100,1000,10000):
 e=1/N;z=(1-e*e)*np.exp(-2j*e);ratio=abs((1-z)/(1-z*(1-e+1j*e)));assert ratio>1.3;control.append([N,float(ratio),float(N*np.log(ratio))])
out=dict(monotone_noncommuting_cases=cases,worst_bound_ratio=worst,complex_adverse=control,pass_all=True)
print(json.dumps(out,indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')
