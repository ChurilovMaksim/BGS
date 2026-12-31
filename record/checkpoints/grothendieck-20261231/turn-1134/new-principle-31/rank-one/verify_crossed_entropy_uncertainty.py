import numpy as np
from scipy.linalg import polar, expm
from itertools import product
from math import log
rng=np.random.default_rng(20261231)
def req(v,msg):
    if not v:raise RuntimeError(msg)
def op(A):return np.linalg.norm(A,2)
def entropy(p):
    p=np.asarray(p);p=p[p>0];return -float(np.sum(p*np.log(p)))
# Exact coherent-analysis/encoding rank cancellation in generic finite tight frames.
# J isometry; rank-r projection; approximate unitary compression polar.
checks=0;worst=0
for n in (9,17,31,53):
 for r in (1,3,5):
  if r>n:continue
  # exact frame as repeated orthonormal basis, perturb rows mildly to avoid trivial case
  J=np.vstack([np.eye(n),np.eye(n)])/np.sqrt(2)
  q=rng.normal(size=(2*n,2*n))+1j*rng.normal(size=(2*n,2*n));q=(q+q.conj().T)/2
  J=expm(1j*.002*q/op(q))@J
  theta=rng.uniform(-np.pi,np.pi,n);F=np.diag(np.exp(1j*theta));phi=np.tile(np.exp(1j*theta),2)
  q=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q=(q+q.conj().T)/2
  W=expm(1j*.004*q/op(q));V=W[:,:r];P=V@V.conj().T
  C=polar(V.conj().T@F@V)[0]
  CP=V@C.conj().T@V.conj().T
  eta=op(CP-P@F.conj().T);eps=op(J@F-np.diag(phi)@J)
  # row-frame vectors J*e_z, no double weighting
  S=P@J.conj().T;prob=np.sum(abs(S)**2,axis=0)/r
  req(abs(sum(prob)-1)<1e-12,'ensemble mass')
  Z=CP@S-S*np.conj(phi)[None,:]
  lhs=0
  for k,p in enumerate(prob):
      if p>1e-20:
        v=S[:,k]/np.sqrt(r*p)
        lhs+=p*np.linalg.norm(CP@v-np.conj(phi[k])*v)**2
  rhs=np.linalg.norm(CP@P@J.conj().T-P@J.conj().T@np.diag(np.conj(phi)),'fro')**2/r
  req(abs(lhs-rhs)<1e-12,'rank averaged identity')
  req(rhs<=(eta+eps)**2+1e-12,'dimension-free bound')
  checks+=1;worst=max(worst,rhs/(eta+eps)**2)
print('coherent rank-cancel controls PASS',checks,'worst ratio',worst)
# Random shifted grid error bound: exact interval measure by dense deterministic shift sample.
checks=0
for K in (4,8,17):
 for _ in range(50):
    a=rng.random();b=(a+rng.uniform(-.2,.2))%1
    d=min(abs(a-b),1-abs(a-b));s=np.arange(10000)/10000/K
    e=np.mean((np.floor(K*((a+s)%1))!=np.floor(K*((b+s)%1))))
    req(e<=min(1,K*d)+2e-4,'random grid bound');checks+=1
print('random grid controls PASS',checks)
# Nonreflection finite torus analogue and correlated Markov-string entropy.
p=np.array([.56,.29,.15]);n=len(p)
req(all(np.max(abs(p-np.array([p[(c-i)%n] for i in range(n)])))>0 for c in range(n)),'no reflected shift')
# build couplings via mixtures of independent, diagonal and random balanced matrices
couplings=[p[:,None]*p[None,:],np.diag(p)]
for _ in range(20):
    A=rng.exponential(size=(n,n))
    for j in range(1000):
        A*= (p/A.sum(axis=1))[:,None];A*=(p/A.sum(axis=0))[None,:]
    req(np.max(abs(A.sum(0)-p))+np.max(abs(A.sum(1)-p))<1e-9,'coupling marginals')
    couplings.append(A)
minmi=10
for A in couplings:
    B=np.zeros((n,n))
    for x,y in product(range(n),repeat=2):B[x,(x+y)%n]+=A[x,y]
    mi=entropy(B.sum(0))+entropy(B.sum(1))-entropy(B)
    req(mi>1e-8,'sum information positive');minmi=min(minmi,mi)
    # stationary correlated source X; conditional C|X memoryless
    T=.16*np.eye(n)+.84*np.tile(p,(n,1));M=4
    xs=list(product(range(n),repeat=M));cs=xs
    joint=np.zeros((len(xs),len(cs)))
    D=B/p[:,None]
    for i,x in enumerate(xs):
        px=p[x[0]]
        for k in range(1,M):px*=T[x[k-1],x[k]]
        for j,c in enumerate(cs):
            joint[i,j]=px*np.prod([D[x[k],c[k]] for k in range(M)])
    Hx=entropy(joint.sum(1));Hc=entropy(joint.sum(0));I=Hx+Hc-entropy(joint)
    deficit=M*entropy(p)-Hx
    req(I+1e-10>=M*mi-deficit,'correlated string information lower')
print('finite nonreflection/entropy floor controls PASS',len(couplings),'min coarse MI',minmi)
# Holevo/Fano on correlated two-symbol cq examples.
for _ in range(40):
    pp=rng.dirichlet(np.ones(4));states=rng.normal(size=(4,2))+1j*rng.normal(size=(4,2));states/=np.linalg.norm(states,axis=1)[:,None]
    rho=np.einsum('c,ci,cj->ij',pp,states,states.conj());S=entropy(np.linalg.eigvalsh(rho))
    errs=[]
    for j in (0,1):
        U=polar(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        pr=abs(states@U.conj())**2
        e=sum(pp[c]*pr[c,1-((c>>j)&1)] for c in range(4));errs.append(e)
    req(entropy(pp)<=S+sum(entropy([e,1-e]) for e in errs)+1e-10,'cq random access entropy')
print('correlated cq Fano/Holevo controls PASS',40)
