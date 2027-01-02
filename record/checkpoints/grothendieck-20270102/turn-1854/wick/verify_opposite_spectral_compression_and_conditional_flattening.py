import json,numpy as np
rng=np.random.default_rng(20270102)
cnt={'two_net':0,'triple_net':0,'weighted_trace':0,'scales':0};errs={k:0. for k in cnt}
def check(k,e,tol):
 cnt[k]+=1;errs[k]=max(errs[k],float(e));
 if not e<=tol: raise RuntimeError((k,e,tol))
for n in (7,13,31):
 t=rng.uniform(-np.pi,np.pi,n); U=np.diag(np.exp(1j*t));r=n//2
 q,_=np.linalg.qr(rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)));P=q@q.conj().T
 clocks=np.arange(-4,5); powers={d:np.diag(np.exp(1j*d*t)) for d in range(-12,13)}
 # Fejer-type smooth positive finite Fourier windows, arbitrary phases.
 a=np.exp(-.4*clocks**2)*(5-abs(clocks))/5;a=a/a.sum();b=np.exp(-.2*clocks**2)*(5-abs(clocks))/5;b=b/b.sum()
 # trigonometric polys chosen as simple Gaussian-window Fejer mixtures; verify Hermitian positivity on sampled mesh.
 theta=np.arange(128)*2*np.pi/128;om=np.pi
 def E(coeff,ang): return sum(c*np.exp(-1j*d*ang)*powers[d] for c,d in zip(coeff,clocks))
 vals=[];vals2=[];avD=0.;avM=0.;avNorm=0.
 for th in theta:
  M=E(a,th);B=E(b,th+om)-b[4]*np.eye(n);D=P@B@P
  vals.append(np.trace(P@M@P@E(b,th+om)))
  vals2.append(np.trace(M@D@D))
  eval,evec=np.linalg.eigh((M+M.conj().T)/2)
  if np.min(eval)<-1e-10: raise RuntimeError('test positive profile')
  Mh=(evec*np.sqrt(np.maximum(eval,0)))@evec.conj().T
  avNorm+=np.sum(np.linalg.svd(Mh@D@Mh,compute_uv=False))/len(theta);avD+=np.trace(M@D@D).real/len(theta);avM+=np.trace(M@P).real/len(theta)
 two=sum(a[i]*b[-i-1]*np.exp(1j*d*om)*np.trace(P@powers[d]@P@powers[-d]) for i,d in enumerate(clocks))
 check('two_net',abs(np.mean(vals)-two),1e-10)
 triple=0j
 for i,d in enumerate(clocks):
  if d==0:continue
  for j,e in enumerate(clocks):
   if e==0 or abs(d+e)>4:continue
   triple+=a[4-d-e]*b[i]*b[j]*np.exp(-1j*(d+e)*om)*np.trace(powers[-d-e]@P@powers[d]@P@powers[e]@P)
 check('triple_net',abs(np.mean(vals2)-triple),1e-10)
 check('weighted_trace',max(avNorm-np.sqrt(avD*avM),0),1e-10)
 # hard approximation HS weighted error via exact theta average.
 soft=P*.98+np.eye(n)*.01
 err=0.
 for th in theta:
  M=E(a,th);G=E(b,th+om)
  err+=abs(np.trace(P@M@P@G)-np.trace(soft@M@soft@G))/len(theta)
 bound=max(np.linalg.norm(E(b,th),2) for th in theta)*a[4]*np.linalg.norm(P-soft,'fro')*(np.linalg.norm(P,'fro')+np.linalg.norm(soft,'fro'))
 check('weighted_trace',max(err-bound,0),1e-10)
for a in (1e-3,1e-5,1e-9,1e-18):
 s=a**.6;L=np.log(1/a);eta=.25
 q=(a**3+s*a*a+s*s*L*a**(1+eta))/(a*s*s)
 check('scales',q,3.)
print(json.dumps({'counts':cnt,'max_values':errs},sort_keys=True))
