import numpy as np
from itertools import product
from scipy.linalg import polar,expm
rng=np.random.default_rng(20261231)
def req(v,msg):
    if not v:raise RuntimeError(msg)
# Uniform Fourier mismatch finite analogue: distinct weights on cyclic 3-grid.
p=np.array([.56,.29,.15]);n=len(p)
hat=lambda q,k:np.sum(q*np.exp(2j*np.pi*k*np.arange(n)/n))
# Min mismatch over simplex numerically sampled, plus every word of length 5.
best=1
for _ in range(20000):
    q=rng.dirichlet(np.ones(n));m=max(abs(hat(p,k)-np.conj(hat(p,k))*hat(q,k)) for k in (1,2))
    best=min(best,m)
req(best>1e-3,'reflection convolution mismatch')
checks=0
for word in product(range(n),repeat=5):
    q=np.bincount(word,minlength=n)/len(word)
    k=max((1,2),key=lambda k:abs(hat(p,k)-np.conj(hat(p,k))*hat(q,k)))
    delta=abs(hat(p,k)-np.conj(hat(p,k))*hat(q,k))
    req(delta>1e-3,'word mismatch')
    # Test all X words with Y determined by exact center word: at least one deviation.
    for xs in (rng.integers(0,n,size=5) for _ in range(6)):
        ys=(np.array(word)-xs)%n
        ny=np.mean(np.exp(2j*np.pi*k*ys/n))-hat(p,k)
        nx=np.mean(np.exp(2j*np.pi*k*(np.array(word)-xs)/n))-np.conj(hat(p,k))*hat(q,k)
        req(max(abs(nx),abs(ny))>=delta/2-1e-12,'deterministic weighted deviation')
        checks+=1
print('finite word mismatch controls PASS',checks,'sampled simplex minimum',best)
# Sequential noncommuting projectors, with correct-state leakage small.
worst=0;checks=0
for r in (3,7,15):
 for m in (3,10,30):
  for _ in range(20):
    v=rng.normal(size=r)+1j*rng.normal(size=r);v/=np.linalg.norm(v)
    ps=[]
    for j in range(m):
        q=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r));q=(q+q.conj().T)/2
        u=expm(1j*.005*q/np.linalg.norm(q,2))@v
        # correct projector onto u; different measurements generally noncommute
        ps.append(np.outer(u,u.conj()))
    E=[np.linalg.norm(v-P@v)**2 for P in ps]
    a=v.copy()
    for P in ps:a=P@a
    req(np.linalg.norm(a-v)<=sum(np.sqrt(E))+1e-12,'sequential telescope')
    success=np.linalg.norm(a)**2;lower=1-2*sum(np.sqrt(E))
    req(success>=lower-1e-12,'all-correct probability')
    worst=max(worst,1-success);checks+=1
print('noncommuting sequential readout PASS',checks,'max failure',worst)
# General fixed sequential projectors define POVM, dimension upper bound.
checks=0
for r in (2,3,5,8):
 for m in (2,3,4):
  for _ in range(10):
    Ps=[]
    for j in range(m):
        q=polar(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)))[0]
        P=q[:,:max(1,r//2)]@q[:,:max(1,r//2)].conj().T;Ps.append([P,np.eye(r)-P])
    words=list(product((0,1),repeat=m));probs=rng.dirichlet(np.ones(len(words)))
    povm=[];success=0
    for p,w in zip(probs,words):
        K=np.eye(r,dtype=complex)
        for j,b in enumerate(w):K=Ps[j][b]@K
        E=K.conj().T@K;povm.append(E)
        v=rng.normal(size=r)+1j*rng.normal(size=r);v/=np.linalg.norm(v)
        success+=p*np.vdot(v,E@v).real
    req(np.linalg.norm(sum(povm)-np.eye(r))<1e-10,'POVM completeness')
    req(success<=r*max(probs)+1e-12,'dimension vs atom upper')
    checks+=1
print('sequential POVM dimension bound PASS',checks)
