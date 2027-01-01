import numpy as np,json
rng=np.random.default_rng(907122)
res=[]
for N in (5,13,31):
 for species in ('clock','clumped','random','vacuum','all_same'):
  if species=='clock': old=np.arange(N)*2*np.pi/N
  elif species=='clumped': old=np.repeat(np.arange(3)*2*np.pi/3,N//3);old=np.r_[old,np.full(N-len(old),5.0)]
  elif species=='random': old=rng.uniform(0,2*np.pi,N)
  elif species=='vacuum': old=np.linspace(0,.01,N)
  else: old=np.zeros(N)
  v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
  Q=np.linalg.qr(np.column_stack([v,np.eye(N)[:,:N-1]]))[0][:,1:]
  C=Q.conj().T@np.diag(np.exp(1j*old))@Q
  lam=np.linalg.eigvals(C)
  W=-N*np.log(np.maximum(abs(lam),1e-300));W=np.maximum(W,0)
  theta=2*np.pi*(np.arange(32768)+.271)/32768
  for M in (.3,1.,3.,float(N)):
    r=np.exp(-M/N);za=r*np.exp(1j*(theta[:,None]-old[None,:])); hh=(1+za)/(1-za)
    H=hh@abs(v)**2; S=(H-1)/(H+1)
    F=np.mean(-np.log(abs(S))); width=(M+np.sum(np.minimum(W,M)))/N
    assert abs(F-width)<.015,(N,species,M,F,width)
    meanq=np.mean(za/(1-za),axis=1); var=np.sum(abs(za/(1-za))**2,axis=1)/N**2
    exact=(r*r/(N*(1-r*r)))*np.real(hh.mean(axis=1))
    assert np.max(abs(exact-var))<1e-8
    rms=np.sqrt(abs(meanq)**2+var)
    assert min(rms)*np.sqrt(1+M)>.08
    assert np.mean(np.real(H))>0
    res.append(dict(N=N,species=species,M=M,jensen=F,width=width,rms_floor=float(min(rms)*np.sqrt(1+M))))
# Numerical adverse real coefficient forms, fixed controls (not proof of uniform theorem).
forms=[np.array([1.]),np.array([1.,-1.]),np.ones(100),np.r_[np.ones(50),-np.ones(50)],np.geomspace(.01,2,70),np.r_[100.,np.full(200,-.495)],np.r_[1.,np.full(200,-.0001)]]
controls=[]
for c in forms:
    yy=np.zeros(200000)
    for a in c: yy+=a*rng.exponential(size=len(yy))
    rms=np.sqrt(np.sum(c*c)+np.sum(c)**2)
    yy/=rms
    neglog=np.mean(np.maximum(-np.log(np.abs(yy)),0))
    assert neglog<3.0
    probs=[]
    for eps in (.1,.01,.001):
        obs=np.mean(abs(yy)<eps);assert obs<=4*eps**(2/3)
        probs.append((eps,obs))
    controls.append({'size':len(c),'negative_log':neglog,'smallball':probs})
# Exact unit-Haar reference distribution finite sum and asymptotic leading sqrt/log.
ref=[]
for M in (1,5,20,100):
    t=np.linspace(0,1,100000)[1:]
    F=np.mean((1-np.exp(-2*M*t))/(2*t))
    j=np.arange(1,10000)/10000
    Fn=np.mean((1-np.exp(-2*M*j))/(2*j))
    assert abs(F-Fn)<.01
    ref.append({'M':M,'limit':float(F),'finite':float(Fn)})
with open('verify_Haar_open_width_entropy.json','w') as f:json.dump({'status':'PASS','finite_entropy_cases':res,'linear_form_controls':controls,'reference_controls':ref},f,indent=2)
