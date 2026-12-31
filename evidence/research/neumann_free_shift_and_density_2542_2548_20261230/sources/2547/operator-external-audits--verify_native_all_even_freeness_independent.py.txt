"""Finite independent controls for alternating interval graph, signed Weyls, mixed sandwich purity."""
if not __debug__: raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from collections import Counter
import itertools, numpy as np, json
rng=np.random.default_rng(692351903); C=Counter();E=Counter();neg=Counter();types=Counter()
def ck(k,x,t=1e-10):
    C[k]+=1;E[k]=max(E[k],float(abs(x)))
    if not abs(x)<=t:raise AssertionError((k,x,t))
def setparts(n):
 z=[0]*n
 def rec(i,h):
    if i==n:
      if all(z.count(j)>=2 for j in range(h+1)):yield tuple(z)
      return
    for j in range(h+2):
      z[i]=j;yield from rec(i+1,max(h,j))
 yield from rec(1,0)
def graph(z):
 n=len(z); classes=[{i for i in range(n) if z[i]==j} for j in sorted(set(z))]
 pairs=[((j-i)%n,i,j) for c in classes for i in c for j in c if i!=j]
 l,i,j=min(pairs); arc=[(i+k)%n for k in range(l+1)];inside=arc[1:-1]
 ck('unique independent interior components',int(len(set(z[a] for a in inside))!=len(inside) or z[i] in [z[a] for a in inside]));types[(n,l,l%2)]+=1
 comp=[min(classes[z[b]]-set(arc)) for b in inside];ck('separate compensators outside arc',int(len(set(comp))!=len(comp)))
 if len(inside)>=2:ck('consecutive mixed free labels',int((inside[0]-inside[1])%2!=1))
 if l%2:C['odd terminal conjugate requires extra V']+=1
 if any(la>l and {z[(k+t)%n] for t in range(1,la)}&{z[k]} for la,k,jj in pairs):neg['arbitrary nonminimal pair loses independence']+=1
 # Check unconstrained exterior coefficients after actual compensated coordinate perturbations.
 for b,c in zip(inside[:2],comp[:2]):
    dv={k:(int(k==b)-int(k==c)) for k in range(n)}
    ck('compensated component sum zero',sum(dv[a] for a in classes[z[b]]))
    ck('no change in later interior tail',sum(abs(dv[k]) for k in inside[2:]))
for n in (2,4,6,8,10):
 for z in setparts(n):graph(z)
# Exact opposite signs in metaplectic ordinary Weyl products checked even across inverse terminal frames.
def unit(n):
  a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a);return q@np.diag(np.diag(r)/abs(np.diag(r)))
def adj(a):return a.swapaxes(-1,-2).conj()
def tau(a):return np.trace(a,axis1=-2,axis2=-1)/a.shape[-1]
def hs(a):return np.sqrt(max(tau(adj(a)@a).real,0))
for n in (3,5,7,9,13):
 ind=np.array(list(itertools.product(range(n),repeat=2))); ni=n*n; jj=np.arange(n)
 ws=np.stack([np.roll(np.diag(np.exp(2j*np.pi*b*jj/n)),a,axis=0) for a,b in ind])
 for sgn in (1,-1):
  u=unit(n)
  if sgn==-1:u=adj(u)
  bv=u@ws@adj(u); L=np.einsum('eij,dij->ed',ws.conj(),bv)/n # Fourier e by d
  compressed=ws # 2nd independent numerical order
  sz=min(n*n,n+4);bs=rng.choice(ni,sz,replace=False);cs=rng.choice(ni,sz,replace=False)
  pb=rng.random(sz);pc=rng.random(sz);pb/=sum(pb);pc/=sum(pc);ww=np.kron(pb,pc)
  tail=unit(n);mixed=(bv[bs,None]@ws[None,cs]@tail).reshape(sz**2,n,n)
  data=mixed.reshape(sz**2,ni)/np.sqrt(n);rho=(data.conj().T*ww)@data
  purity=np.trace(rho@rho).real
  # difference coordinates independently formed from original cyclic pairs
  bc=(ind[bs][None,:,:]-ind[bs][:,None,:])%n;kc=(ind[cs][:,None,:]-ind[cs][None,:,:])%n
  ii=bc[:,:,0]*n+bc[:,:,1];jjj=kc[:,:,0]*n+kc[:,:,1]
  db=np.zeros(ni);dc=np.zeros(ni);np.add.at(db,ii.ravel(),np.outer(pb,pb).ravel());np.add.at(dc,jjj.ravel(),np.outer(pc,pc).ravel())
  via=float(dc@(abs(L)**2)@db)
  ck('mixed double smoothing purity actual opposite differences',purity-via)
  g2=abs(data.conj()@data.T)**2;g2=g2.reshape(sz,sz,sz,sz)
  via2=(abs(L)**2)[jjj[None,:,None,:],ii[:,None,:,None]]
  ck('complete individual Gram sign and common tail',np.max(abs(g2-via2)))
  X=(mixed@adj(tail)).reshape(sz**2,-1)/np.sqrt(n)
  ck('common arbitrary right unitary cancels',max(abs((X.conj()@X.T-data.conj()@data.T).ravel())))
  # If tail depends on the contributing labels, the Gram argument really fails.
  neg['dependent inverse tail collapses Gram to rank-one']+=int(abs(1-purity)>.1)
  ids=rng.choice(ni,sz,replace=False); top=ws[ids].reshape(sz,ni)/np.sqrt(n)
  prob=float(sum(ww*np.sum(abs(top.conj()@data.T)**2,axis=0)))
  ck('rank cutoff times mixed purity via HS',max(0,prob-np.sqrt(sz*purity)))
  nu=rng.normal(size=sz)+1j*rng.normal(size=sz);nu/=sum(abs(nu))
  cc=lambda x:sum(w*ws[a]@x@adj(ws[a]) for a,w in zip(ids,nu))
  mult=np.array([tau(adj(w)@cc(w)) for w in ws]); z=rng.choice(ni,sz,replace=False);remaining=np.ones(ni,dtype=bool);remaining[z]=False
  exact=sum(ww*np.array([hs(cc(x))**2 for x in mixed]));pZ=float(sum(ww*np.sum(abs(ws[z].reshape(sz,ni).conj()@data.T/np.sqrt(n))**2,axis=0)))
  upper=np.max(abs(mult[z])**2)*pZ+np.max(abs(mult[remaining])**2)*(1-pZ)
  ck('Schwartz multiplier retained-tail bound for complex weights',max(0,exact-upper))
  for leng in range(1,8):
    S=np.eye(n,dtype=complex)
    for t in range(leng-1):
      a=int(rng.integers(ni));S=S@(bv[a] if t%2==0 else ws[a])
    k=ind[int(rng.integers(ni))];k0=int(k[0]*n+k[1]);V=u if leng%2 else np.eye(n);R=unit(n)
    ans=0j
    for a,h in zip(ids,nu):
      km=(k-ind[a])%n;wkm=ws[km[0]*n+km[1]]
      ph=tau(wkm@adj(adj(ws[a])@ws[k0]));ans+=h*np.conj(ph)*tau(ws[a]@S@V@wkm@adj(V)@R)
    t2=tau(cc(S@V)@ws[k0]@adj(V)@R)
    ck('endpoint removal all arc parities / reflected calendar',ans-t2)
    if leng%2:
      wrong=tau(cc(S)@ws[k0]@R);neg['odd-parity bare tail is wrong']+=int(abs(ans-wrong)>1e-8)
if any(neg[k]<5 for k in ['arbitrary nonminimal pair loses independence','dependent inverse tail collapses Gram to rank-one','odd-parity bare tail is wrong']):raise AssertionError(neg)
print(json.dumps({'scope':'finite graph / cyclic Weyl contracts, not actual long-time native asymptotic', 'counts':dict(C),'max_errors':dict(E),'negative_controls':dict(neg),'minimal_pair_parities':{str(k):v for k,v in types.items()}},sort_keys=True,indent=2))
