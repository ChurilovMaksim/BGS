"""Finite singular-kernel, weighted-interpolation and mode-count gates. No random-phase surrogate in native finite signed-operator calculations."""
import math,collections,random,json
from collections import Counter
import numpy as np
from scipy.special import logsumexp,gammaln
cnt=Counter();neg=Counter();err={};examples=[];spectral=[];rng=random.Random(801341);ng=np.random.default_rng(9071)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 cnt[k]+=int(n)
def eq(k,a,b,tol=4e-9):
 a,b=np.broadcast_arrays(a,b);z=float(np.max(abs(a-b)));err[k]=max(err.get(k,0),z);ck(k,z<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
def roots(L,m):
 B=np.linalg.matrix_power(L,m)-np.eye(2,dtype=np.int64);D=abs(int(B[0,0]*B[1,1]-B[0,1]*B[1,0]));J=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]]);G={(0,0)};q=collections.deque(G)
 while q:
  x=q.popleft()
  for i in range(2):
   z=tuple((x+J[:,i])%D)
   if z not in G:G.add(z);q.append(z)
 return D,np.array(sorted(G))
L=np.array([[3,-4],[-2,3]],np.int64); orders=[2,2.0007,2.075,2.3,2.61,math.sqrt(8),3.25,4.7,6.51,9.3]
for m in (2,3,4,5):
 D,g=roots(L,m);ck('true periodic group order',g.shape==(D,2));key=lambda z:z[...,0]*D+z[...,1];keys=key(g);index=lambda z:np.searchsorted(keys,key(z%D));rot=index(g@L.T);S=[np.arange(D)]
 for _ in range(m-1):S.append(rot[S[-1]])
 S=np.array(S);minimum=S.min(axis=0);reps,ori=np.unique(minimum,return_inverse=True);size=np.bincount(ori);pr=size[ori]==m
 pi=1+.39*np.sin(minimum*.34763);pi/=pi.sum();u=np.bincount(ori,weights=pi);K=len(reps);c=(g+D//2)%D-D//2;y=c@L.T;cl=(y==(y+D//2)%D-D//2).all(axis=1)
 for v in ([1,2,m] if m>=3 else [1,2]):
  if m==5 and v==m:continue
  gd=np.logical_or.reduce([np.logical_and.reduce([cl[S[(i+j)%m]] for j in range(v)]) for i in range(m)])
  # Orbital quotient by actual reroot-invariance, no incomplete slices of a chosen movie.
  b=np.zeros((K,K),bool)
  for a in range(m):
   for j in range(0,K,75):b[j:j+75]|=gd[index(g[reps[j:j+75],None,:]-g[S[a,reps]][None,:,:])]
  b=b&((size==m)[:,None])&((size==m)[None,:])&~np.eye(K,dtype=bool);Q=b|np.eye(K,dtype=bool);d=np.maximum((Q|Q.T)@u,1e-300)
  phase=np.exp(2j*np.pi*((np.arange(K)**2+15*np.arange(K))%59)/59);small=.0605;bo=lambda r:np.logical_and.reduce([(abs(c[S[t%m]])<D*r).all(axis=1) for t in range(v+1)])
  dis=g[bo(small)];cover=g[bo(2*small+1e-12)]
  alive=np.ones(D,bool);used=np.zeros(D,bool);de=[];deQ=[]
  for x in range(D):
   if not alive[x]:continue
   alive[index(g[x]+cover)]=False;vi=index(g[x]+dis);ck('actual Bowen packets disjoint',not used[vi].any(),len(vi));used[vi]=True
   z=np.bincount(ori[vi],weights=pi[vi]*pr[vi],minlength=K);nz=z[z>0]
   if len(nz):de.append(nz.sum()-np.dot(nz,nz)/nz.sum());deQ.append(nz.sum())
  for label,mask,pin in [('B',b,de),('D+B',Q,deQ)]:
   real=np.sqrt(u[:,None]*u[None,:])*mask
   # Only unitary external Fourier/detector gauges are suppressed for the singular values; verify explicitly in small systems.
   if real.shape[0]<=110:
    U=np.fft.fft(np.eye(K))/np.sqrt(K);B=U@(phase[:,None]*real*phase[None,:].conj())@U.conj().T;eq('signed Bloch unitary frame singular invariance',np.linalg.svd(B,compute_uv=False),np.linalg.svd(real,compute_uv=False))
   s=np.linalg.svd(real,compute_uv=False)
   for t in orders:
    lo=sum(max(0,a)**t for a in pin);ob=float(np.sum(s**t));hi=float(u@(d**(t-1)))
    ck('true native fractional packet lower bound',lo<=ob+3e-13);ck('true native fractional interpolation upper bound',ob<=hi+3e-13)
    if label=='B' and t==2.61:
     examples.append([m,v,round(lo,9),round(ob,9),round(hi,9)]);no('strict native primitive signed packet is nonempty',lo>1e-9)
  if v==m:ck('no fake fractional moment at full threshold',not b.any())
# Direct three-lines boundaries with nonnormal complex-directed kernels, arbitrary nonuniform mass; dual witness normalized in S_{t'}.
for n in (5,9,16,27):
 for it in range(7):
  mu=ng.random(n)+.05;mu/=mu.sum();a=ng.random((n,n))<.32;np.fill_diagonal(a,True);de=(a|a.T)@mu;b=a*ng.random((n,n))*np.exp(2j*np.pi*ng.random((n,n)));K=b*np.sqrt(mu[:,None]*mu[None,:]);U,s,H=np.linalg.svd(K,full_matrices=False)
  for t in (2.03,2.5,3.14159,5.63,9.5):
   theta=1-2/t;dp=t/(t-1);norm=np.sum(s**t)**(1/t);nu=(s/norm)**(t-1);A=mu@de**(t-1)
   def pair(z):
    p=de**((t-2)/4-z*t/4);Kz=p[:,None]*K*p[None,:];H2=H.conj().T@(nu[:,None]**(dp*(1+z)/2)*U.conj().T);return Kz,H2,complex(np.trace(Kz@H2))
   eq('duality at interpolation parameter',pair(theta)[2],norm);ck('nonnormal real-order Schur-HS bound',norm**t<=A+4e-13)
   for im in (0,.4,1.89,-1.31):
    l,dl,wl=pair(1j*im);r,dr,wr=pair(1+1j*im);ck('entire left HS boundary',np.linalg.norm(l,'fro')**2<=A+4e-13);ck('entire right Schur boundary',np.linalg.norm(r,2)<=1+4e-13);eq('left dual HS normalization',np.linalg.norm(dl,'fro'),1);eq('right dual trace normalization',np.linalg.svd(dr,compute_uv=False).sum(),1)
   no('matrix kernel can be genuinely nonnormal',np.linalg.norm(K@K.conj().T-K.conj().T@K)>1e-5)
# Soluble singular pressure model, including real nonintegral temperature and actual optimal top-energy singular truncation.
def logP(a,t):return math.log(a**t+(1-a)**t)
def X(a,t):
 p=a**t/(a**t+(1-a)**t);return -p*math.log(a)-(1-p)*math.log(1-a), -p*math.log(p)-(1-p)*math.log1p(-p)
def top(logrank,a,n):
 rank=math.floor(math.exp(logrank)); logs=[]; L=math.log(a);M=math.log1p(-a)
 for j in range(n,-1,-1):
  if rank<=0:break
  k=min(math.comb(n,j),rank);rank-=k;logs.append(math.log(k)+2*(j*L+(n-j)*M))
 return float(logsumexp(logs))
for a in (.57,.64,.71):
 for n in (25,70,169,330,620,930):
  js=np.arange(n+1);lc=gammaln(n+1)-gammaln(js+1)-gammaln(n-js+1);ls=js*math.log(a)+(n-js)*math.log1p(-a);rate=-ls/n
  for t in (2,2.07,2.4,2.85,3.7,5.4):
   alpha,H=X(a,t);P=logP(a,t);z=logsumexp(lc+t*ls);eq('complete fractional singular partition, independent multiplicities',z/n,P,tol=4e-12);eq('physical entropy Legendre identity in calibration',P+t*alpha,H,tol=4e-12)
   mask=rate<=alpha+1e-15;nc=logsumexp(lc[mask]);en=logsumexp((lc+2*ls)[mask]);ck('exact counting threshold microcanonical entropy within type correction',abs(nc/n-H)<5*math.log(n+1)/n);ck('energy threshold rate includes amplitude shift',abs(en/n-(H-2*alpha))<6*math.log(n+1)/n)
   best=top(H*n,a,n);ck('best exponential rank concentration within type correction',abs(best/n-(H-2*alpha))<5*math.log(n+1)/n)
   if t>2:
    ck('strict pressure tangent, not bare linear',H-2*alpha-logP(a,2)<0)
    # finite Chernoff for both tilted directions; dependent on temperature being INTERIOR
    e=.05
    for sign in (-1,1):
     tail=sign*(rate-alpha)>=e
     j=.03*sign
     if tail.any():
      prob=logsumexp((lc+t*ls)[tail])-z; rhs=n*(logP(a,t-j)-P-j*alpha-abs(j)*e)
      ck('positive and negative tilt control actual escort mass',prob<=rhs+2e-10)
    if 2<t<4:no('integer interpolation returns the wrong internal pressure',logP(a,2)*(4-t)/2+logP(a,4)*(t-2)/2>P+1e-6)
   if t==2 and n>=620:
    frac=math.exp(best-z);no('threshold exponential rate zero does not mean full energy',.25<frac<.8)
   if t==2.4 and n>=620:spectral.append([a,n,round(alpha,5),round(H,5),round(nc/n,5),round((best-n*logP(a,2))/n,6)])
  # Invisible extra tiny singulars: preserve every t>=2 exponential pressure, carry 50% of HS mass outside ranged branch.
  P2=logP(a,2);c=X(a,2)[0]+.29
  for t in (2,2.1,2.8,3.25,4.35):
   add=(P2+(2-t)*c)*n;new=float(np.logaddexp(n*logP(a,t),add));ck('small-mode reservoir preserves pressure half-line within finite ln2 bound',0<=new-n*logP(a,t)<=math.log(2)+2e-13)
   if t==2:no('far small tail can carry half the HS mass unseen at real order >2',abs(math.exp(add-new)-.5)<2e-11)
for tag in ['strict native primitive signed packet is nonempty','matrix kernel can be genuinely nonnormal','integer interpolation returns the wrong internal pressure','threshold exponential rate zero does not mean full energy','far small tail can carry half the HS mass unseen at real order >2']:ck('required negative '+tag,neg[tag]>0)
print(json.dumps({'status':'PASS','nchecks':sum(cnt.values()),'kernels':dict(cnt),'negative':dict(neg),'max_errors':err,'native_orbital_fractional_moment_examples':examples,'known_pressure_reconstruction_examples':spectral,'scope':'full genuine small group contact masks, nonnormal interpolation; independent exact-soluble temperature and rank-shape controls. Does not extend to t<2 or asymptotic fixed-cold spacings.'},sort_keys=True,indent=2))
