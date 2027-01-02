"""Finite authentic two-tape processes, full Ad swap, one-body rank split, two-sided nonunitary POVM and idle ancillas."""
from collections import Counter
from itertools import product
import numpy as np, math,json
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(265910);C=Counter();adv=set()
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def hs(x):return np.linalg.norm(x,'fro')/math.sqrt(len(x))
def sh(x):return x/hs(x)
def ad(a):return np.kron(a,a.conj())
def capmat(q,s,sv):return q@np.diag(sv)@s
for n in [2,3,5,7,11,17,41]:
 d=n*n;I=np.eye(n);i=np.arange(n);A0,B0=unit(n),unit(n);Evec=I.ravel()/math.sqrt(n)
 for it in range(7):
  L,R,U,V=[unit(n) for _ in range(4)];S=unit(n);T=unit(n);Y=sh(rng.random((n,n))+1j*rng.random((n,n)));other=unit(n)
  for sv in [np.ones(n),np.hstack([np.sqrt(n),np.zeros(n-1)]),np.linspace(.1,2.4,n),[1+i%3 for i in range(n)]]:
   X=sh(capmat(S,T,sv));q,sa,u=np.linalg.svd(X,full_matrices=False)
   true=abs(np.trace(Y.conj().T@R@X@L)/n)**2
   if n<=7:
    ty,tx,qa,pa=ad(Y.conj().T),ad(X),ad(R),ad(L);lhs=np.trace(ty@qa@tx@pa);out=np.einsum('ij,ji->',ty@qa,tx@pa)
    ck(abs(lhs-d*true)<5e-12 and abs(out-lhs)<7e-12,'full original interleaved two-endpoint swap trace for arbitrary nonunitary probes')
    p0=np.eye(d)-np.outer(Evec,Evec);trunc=1+np.trace(p0@ty@p0@qa@p0@tx@p0@pa@p0)
    if abs(trunc-lhs)>.3:adv.add('two nonunitary insertions cannot use only mixed traceless plus scalar; cross blocks matter')
   for cutoff in [1.01,1.35,1.62,2.3]:
    lo=(q*sa*(sa<=cutoff))@u;hi=(q*sa*(sa>cutoff))@u;k=int(np.sum(sa>cutoff));ck(np.max(abs(X-lo-hi))<2e-13 and k<=n/cutoff**2+1e-12 and np.linalg.norm(lo,2)<=cutoff+2e-13,'normalized SVD split, true N/D² rarity and operator ceiling on two-sided inputs')
    hterm=abs(np.trace(Y.conj().T@R@hi@L)/n)**2;expect=(k/n)*(np.trace(Y@Y.conj().T@R@hi@hi.conj().T@R.conj().T)/n).real
    ck(hterm<=expect+5e-13 and expect>=-1e-13,'actual physical rank/N one-leg damping; P is arbitrary and can be correlated with Q')
    a=hs(lo)**2;Ucut=L@lo@R;join=abs(Ucut)**2/n;boo=cutoff**2/n
    ck(abs(join.sum()-a)<2e-12 and max(join.sum(0),default=0)<=boo+2e-12 and max(join.sum(1),default=0)<=boo+2e-12,'subnormalized positive endpoint meshes are dominated pointwise after low cut, not divided by their mass')
    if np.max(abs(join.sum(0)-a/n))>.02 or np.max(abs(join.sum(1)-a/n))>.02:adv.add('nonunitary X gives nonfixed single-realization coherent marginals')
 # True finite phase-space Weyl one-design and independent two-sided action around a single nonunitary X, with rank one SVD input.
 X=sh(A0[:1,:].conj().T@B0[:1,:]);a=hs(X)**2
 if n<=11:
  W=[np.roll(I,s,axis=0)*np.exp(2j*np.pi*k*i/n) for s,k in product(range(n),repeat=2)];Q=np.zeros((n,n));wrong=np.zeros((n,n));E=np.zeros((n,n));Y=sh(A0[:1,:].conj().T@B0[:1,:]);Nlo=len(W)
  for w in W:
   E+=abs(A0@w@X@B0)**2/n/Nlo;wrong+=abs(w@X@w.conj().T)**2/n/Nlo
   for v in W:Q+=abs(w@X@v)**2/(n*Nlo**2)
  ck(np.max(abs(Q-a/n**2))<4e-12,'genuine positive two sided independent label groups have exact joint mesh barycentre for rank-one X')
  if np.max(abs(wrong-Q))>1e-4 or np.max(abs(E-Q))>1e-4:adv.add('one side or perfectly coupled two-sided twirls do not give the needed product barycentre for arbitrary middle input')
  # passive ancilla explicit: local nondepolarizing Weyl subchannel on physical process space of dimension n.
  for memory in [1,2,4,9]:
   for q in range(4):
    base=rng.normal(size=(n,memory))+1j*rng.normal(size=(n,memory));base/=np.linalg.norm(base);target=rng.normal(size=(n,memory))+1j*rng.normal(size=(n,memory));target/=np.linalg.norm(target)
    if q==1:target=base.copy()
    coeff=np.array([np.sum(target.conj()*(w@base),axis=0) for w in W]);amp=np.mean(abs(np.sum(coeff,axis=1))**2);mink=sum(np.sqrt(np.mean(abs(coeff)**2,axis=0)))**2;local=(sum(np.linalg.norm(base,axis=0)*np.linalg.norm(target,axis=0)))**2/n
    ck(amp<=mink+3e-14 and abs(mink-local)<6e-14 and local<=1/n+2e-14,'same physical draw true idle-reference bound via L² triangle for entangled input AND entangled output test')
    if np.max(abs(coeff[:,0]-coeff[:,-1]))>1e-4 and memory>1:adv.add('ancilla coefficients share the same draw; not a product expectation')
# Integer two-dimensional biased, nonidentical marginals with subprobability and genuine relative-radius f plus transfer TV. Exhaust every site event and difference, including X_low=0.
for q in range(3,10):
 for ss in range(5):
  raw=rng.integers(0,7,(q,q));pa=rng.integers(1,7,q);pb=rng.integers(1,7,q);p=raw/(2*max(1,raw.sum()));D=1+max(np.max(p.sum(0)/(pb/sum(pb))),np.max(p.sum(1)/(pa/sum(pa))));a=p.sum();dist=np.indices((q,q));d=(dist[0]-dist[1])%q;eta=np.bincount(d.flatten(),weights=p.flatten(),minlength=q)
  for r in range(2):
   close=np.fromfunction(lambda x,y:np.minimum((x-y)%q,(y-x)%q)<=r,(q,q),dtype=int)
   for mask in range(1,2**q):
    S=np.array([(mask>>j)&1 for j in range(q)]);T=(close@S>0).astype(int);b1=pa@(1-S)/sum(pa)
    for t in range(q):
     rr=D*(b1+sum(pb[j]*T[(j+t)%q] for j in range(q))/sum(pb));ck(eta@close[t]<=rr+5e-14,'every true positive subprobability joining displacement tested using different DOMINATING marginals and the closed neighborhood')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=sorted(adv),scope='finite true operator identities and sensitive different-mesh/ancilla controls, not an estimate of the asymptotic exponent'),sort_keys=True,indent=2))
