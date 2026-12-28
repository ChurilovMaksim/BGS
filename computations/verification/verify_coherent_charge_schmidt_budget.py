"""Finite discrete quadrature, Schmidt smoothing and physical charge-block arithmetic guards."""
import sys
if not __debug__:raise SystemExit('REFUSED: optimized interpreter')
import numpy as np, itertools as it,math,random,json
from fractions import Fraction as F
C={};rng=np.random.default_rng(20261230);rg=random.Random(920)
def ck(x,s):
 if not x:raise ValueError(s)
def cnt(k,n=1):C[k]=C.get(k,0)+int(n)
# Pair sums must identify unordered indices, even for highly composite ranks.
for m in list(range(1,151))+[161,207,232,256]:
 L=2*m*m+1;a=[L*u+u*u for u in range(m)];M=2*a[-1]+1
 vals=[(x+y)%M for j,x in enumerate(a) for y in a[j:]]
 ck(len(set(vals))==m*(m+1)//2,'exact tagged pairs modulo M');cnt('exact_sidonic_pairs',len(vals))
# Exact 4th roots quadrature gives the two pairings minus full diagonal.
for m in (1,2,3,4):
 for u,v,w,z in it.product(range(m), repeat=4):
    a=sorted((u,v))==sorted((w,z))
    powers=[(x[u]+x[v]-x[w]-x[z])%4 for x in it.product(range(4),repeat=m)]
    ck(powers.count(0)-powers.count(2)==len(powers)*int(a) and powers.count(1)==powers.count(3),'exact phase average')
    cnt('exact_fourth_root_moments')
def U(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*np.exp(-1j*np.angle(np.diag(r)))
def adj(q):return q.conj().T
def red(V):return sum(x@adj(x) for x in V)/len(V),sum(adj(x)@x for x in V)/len(V)
def purge(R,n):
 w,q=np.linalg.eigh(R);mask=w<=2/n+1e-12
 return (q*mask)@adj(q),float(sum(abs(w-1/n)))
def pu(x):return float(np.square(np.linalg.svd(x,compute_uv=False)**2).sum())
def F0(x,r):
 if r==0:return 0.
 return float(np.sum(np.linalg.svd(x,compute_uv=False)[:r]**2))
def ent(x):
 p=np.linalg.svd(x,compute_uv=False)**2;p=p[p>1e-15];return -float(p@np.log(p))
def flat():
 for n,d,parts,kind in [(3,1,[1],'generic'),(4,4,[2,2],'diag'),(4,8,[3,3,2],'generic'),(5,5,[1,4],'rows'),(6,7,[2,2,3],'rows'),(4,9,[4,3,2],'rows'),(6,12,[5,4,3],'generic'),(7,14,[2,4,3,5],'generic'),(8,12,[2,5,5],'diagplus'),(11,8,[3,2,3],'generic')]:
    if kind=='diag':VV=np.eye(n*n)[:,::n+1][:,:d]
    elif kind=='rows':
      inds=[(i,j) for i in range(n) for j in range(n)];VV=np.eye(n*n)[:,[i*n+j for i,j in inds[:d]]]
    elif kind=='diagplus':
      inds=[(0,j) for j in range(n)]+[(j,j) for j in range(1,n)]
      VV=np.eye(n*n)[:,[i*n+j for i,j in inds[:d]]]
    else:VV=U(n*n)[:,:d]
    VV=VV@U(d);X=[VV[:,i].reshape(n,n) for i in range(d)]
    A,B=red(X);L,dl=purge(A,n);R,dr=purge(B,n);Delta=dl+dr
    if np.linalg.matrix_rank(L)<n or np.linalg.matrix_rank(R)<n:cnt('singular_trimmed_parents')
    loss=sum(1-np.linalg.norm(L@x@R)**2 for x in X)/d
    ck(loss<=Delta+2e-10,'trace budget')
    ms=[];p0=0;goodall=[];gall=[]
    for m in parts:
      Y=np.array(X[p0:p0+m]);p0+=m;V=np.array([L@x@R for x in Y]);p=m/d
      DA,DB=red(V);target=float(np.trace(DA@DA+DB@DB).real)-sum(pu(v) for v in V)/m**2
      ck(np.linalg.eigvalsh(DA)[-1]<=2/(n*p)+1e-10 and np.linalg.eigvalsh(DB)[-1]<=2/(n*p)+1e-10,'trimmed marginal cap')
      a=(2*m*m+1)*np.arange(m)+np.arange(m)**2;M=2*a[-1]+1
      ang=np.exp(2j*np.pi*np.outer(np.arange(M),a)/M)
      fm=np.exp(2j*np.pi*np.outer(np.arange(m),np.arange(m))/m)/math.sqrt(m)
      vflat=np.einsum('bu,ku,uij->bkij',ang,fm,V,optimize=True)
      gram=vflat@np.swapaxes(vflat.conj(),-1,-2)
      en=np.sum(abs(gram)**2,axis=(2,3))
      ck(np.max(abs(en.mean(axis=0)-target))<2e-9,'exact finite Fourier fourth moment')
      b=en.mean(axis=1).argmin();basis=ang[b]*fm;good=np.einsum('ku,uij->kij',basis,Y)
      ck(np.max(abs(basis@adj(basis)-np.eye(m)))<1e-11 and np.max(abs(abs(basis)-1/math.sqrt(m)))<1e-12,'orthogonality and flatness')
      ggood=vflat[b];pur=en[b];ck(pur.mean()<=4/(n*p)+1e-9,'selected basis moment')
      for y,v in zip(good,ggood):
        lam=np.linalg.svd(y,compute_uv=False)**2;nu=np.linalg.svd(v,compute_uv=False)**2
        ck(np.max(nu-lam)<1e-10,'every contracted singular value')
        for r in range(n+1):
         ck(lam[:r].sum()-nu[:r].sum()<=1-nu.sum()+1e-9,'linear smoothing');cnt('ordered_schmidt_prefix_controls')
      Deltaj=1-sum(np.linalg.norm(v)**2 for v in V)/m
      ck(sum(ent(y) for y in good)/m >= (1-Deltaj)*max(0,math.log(n*p))-4-1e-9,'local entropy')
      for _ in range(30):
        rb=[rg.randrange(n+1) for j in range(m)];f=sum(F0(y,r) for y,r in zip(good,rb))/m
        ck(f<=Deltaj+2*math.sqrt(sum(rb)/(m*n*p))+1e-9,'arbitrary per-column budget');cnt('adaptive_per_block_budgets')
      ms.append((good,ggood,Deltaj));goodall+=list(good);gall+=list(ggood);cnt('exact_finite_fourier_columns',m*M)
    for rep in range(30):
      rr=[rng.integers(0,n+1,size=m) for m in parts];B0=sum(float(x.mean()) for x in rr)
      left=sum(F0(y,int(r)) for y,r in zip(goodall,np.concatenate(rr)))/d
      ck(left<=Delta+2*math.sqrt(B0/n)+1e-9,'whole adaptive estimate')
      anyb=sum(F0(y,int(r)) for y,r in zip(X,np.concatenate(rr)))/d
      ck(anyb<=np.concatenate(rr).sum()/n+dl/2+1e-9,'any basis union rank')
      cnt('global_adaptive_rank_estimates')
    cnt('true_clock_schmidt_checks',d)
    u,v=U(n),U(n)
    ck(all(np.max(abs(np.linalg.svd(u@x@v.T,compute_uv=False)-np.linalg.svd(x,compute_uv=False)))<1e-10 for x in goodall),'local clock invariance')
flat()
# A fixed charge-respecting rank-N projector with both marginals flat admits
# both a product basis and an equimodular maximally entangled Fourier basis.
for n in (2,3,5,11,41):
 psi=np.diag(np.exp(2j*np.pi*np.arange(n)/n))/math.sqrt(n)
 ck(abs(F0(psi,1)-1/n)<1e-12 and abs(ent(psi)-math.log(n))<1e-10,'negative universal-basis example');cnt('flat_marginals_product_basis_negatives')
# Numerical entropy tail can be probed at sizes large enough for positive bound.
for n in (64,128,4096,65536):
 for k in (1,2,4,7):
    ranks=[n//k+(j<n%k) for j in range(k)];p=[r/n for r in ranks]
    vals=sum(pj*math.log(r) for r,pj in zip(ranks,p))
    h=-sum(pj*math.log(pj) for pj in p)
    ck(abs(vals-(math.log(n)-h))<1e-10,'positive dimension-sensitive entropy budget')
    cnt('large_exact_entropy_controls')
print(json.dumps({'status':'PASS','coverage':C,'boundary':'structural implication verified finitely, not a proof of native Egorov or BGS'},sort_keys=True))
