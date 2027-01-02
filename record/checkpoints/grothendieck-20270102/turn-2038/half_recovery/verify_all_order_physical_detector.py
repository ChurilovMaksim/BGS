import numpy as np,itertools,math,json
rng=np.random.default_rng(20270102);errs={'phase_inclusion':0.,'center_tensor':0.,'cycle_detector':0.};checks=0
N=3
W=[]
for a,b in itertools.product(range(N),repeat=2):
 Q=np.zeros((N,N),complex)
 for j in range(N):Q[j,(j+b)%N]=np.exp(2j*np.pi*a*(j+b/2)/N)
 W.append(Q)

def kron_all(mats):
 K=np.array([[1]],complex)
 for M in mats:K=np.kron(K,M)
 return K

def perm_matrix(p):
 q=len(p);D=N**q;S=np.zeros((D,D),complex)
 for multi in itertools.product(range(N),repeat=q):
  out=tuple(multi[p[i]] for i in range(q)); S[np.ravel_multi_index(out,(N,)*q),np.ravel_multi_index(multi,(N,)*q)]=1
 return S

def cycles(p):
 seen=set();out=[]
 for i in range(len(p)):
  if i in seen:continue
  q=[];j=i
  while j not in seen:seen.add(j);q.append(j);j=p[j]
  out.append(q)
 return out

def compositions(q,j):
 if j==1:yield (q,);return
 for i in range(1,q-j+2):
  for x in compositions(q-i,j-1):yield (i,)+x
# Phase inclusion-exclusion at fixed actual translated rank-one centers, direct finite phase/subset sum.
for q in [1,2,3]:
 v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
 vs=[W[int(rng.integers(len(W)))]@v for _ in range(q)];perms=list(itertools.permutations(range(q)))
 T=np.zeros((N**q,N**q),complex); phases=np.exp(2j*np.pi*np.arange(q+1)/(q+1))
 for alpha in itertools.product(phases,repeat=q):
  for mask in range(1<<q):
   x=sum((alpha[i]*vs[i] for i in range(q) if mask>>i&1),np.zeros(N,complex));P=np.outer(x,x.conj())
   T+=(-1)**(q-mask.bit_count())*kron_all([P]*q)
 T/=(q+1)**q
 exact=sum((kron_all([np.outer(vs[a[i]],vs[b[i]].conj()) for i in range(q)]) for a in perms for b in perms),np.zeros_like(T))
 errs['phase_inclusion']=max(errs['phase_inclusion'],np.max(np.abs(T-exact)));checks+=1
# Exact independent center twirl of each column outer product, then sum all balanced center orderings.
for q in [1,2,3,4]:
 perms=list(itertools.permutations(range(q))); SM={p:perm_matrix(p) for p in perms}
 for r in [1,2,3]:
  V=rng.normal(size=(N,r))+1j*rng.normal(size=(N,r));V/=np.linalg.norm(V,2);P=V@V.conj().T
  avg={(i,j):sum((np.outer(w@V[:,i],(w@V[:,j]).conj()) for w in W),np.zeros((N,N),complex))/len(W) for i in range(r) for j in range(r)}
  # For each relative permutation p and fixed ket order, evaluate explicit averaged column products.
  T=np.zeros((N**q,N**q),complex)
  for p in perms:
   Z=np.zeros_like(T)
   for idx in itertools.product(range(r),repeat=q):Z+=kron_all([avg[idx[i],idx[p[i]]] for i in range(q)])@SM[p]
   T+=math.factorial(q)*Z
  WT={p:np.prod([np.trace(np.linalg.matrix_power(P,len(c))) for c in cycles(p)]) for p in perms}
  exact=math.factorial(q)/N**q*sum((WT[p]*SM[p] for p in perms),np.zeros_like(T))
  errs['center_tensor']=max(errs['center_tensor'],np.max(np.abs(T-exact)));checks+=1
  U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];z=.8*np.exp(.3j); B=z*U@np.linalg.inv(np.eye(N)-z*U);tr=np.trace(B)
  # Tensor trace composition with cycle orientation; explicit contraction and subtraction of all non-highest terms.
  C=tuple((i+1)%q for i in range(q)); CC=SM[C]; invC=tuple(C.index(i) for i in range(q)); total=0j; lower=0j
  for j in range(1,q+1):
   for ns in compositions(q,j):
    inds=set(np.cumsum(ns)-1);Bs=kron_all([B if i in inds else np.eye(N) for i in range(q)])
    c=math.factorial(q)/j/math.prod(math.factorial(k) for k in ns)
    total+=c*np.trace(T@Bs@CC)
    for p in perms:
     if j==q and p==invC:continue
     lower+=c*math.factorial(q)/N**q*WT[p]*np.trace(SM[p]@Bs@CC)
  target=math.factorial(q)*math.factorial(q-1)*np.trace(np.linalg.matrix_power(P,q))*(tr/N)**q
  errs['cycle_detector']=max(errs['cycle_detector'],abs(total-lower-target));checks+=1
assert max(errs.values())<1e-8,errs
print(json.dumps({'scope':'finite actual Weyl center twirl and phase inclusion-exclusion permutation tensor, polynomial logdet cycle detector q<=4','checks':checks,'max_errors':errs},indent=2))
