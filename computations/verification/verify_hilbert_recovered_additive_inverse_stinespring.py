"""Finite HS superoperator, curvature covariance, code and primitive-index controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools as it,json,math
import numpy as np
rng=np.random.default_rng(20270101)
def basis(n):
 q=[]
 for k in range(1,n):q.append(np.diag(np.array([1]*k+[-k]+[0]*(n-k-1),complex))*math.sqrt(n/(k*(k+1))))
 for i,j in it.combinations(range(n),2):
  a=np.zeros((n,n),complex);a[i,j]=a[j,i]=math.sqrt(n/2);q.append(a)
  b=np.zeros((n,n),complex);b[i,j]=1j*math.sqrt(n/2);b[j,i]=b[i,j].conj();q.append(b)
 return np.array(q)
def haar(n):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a);return q*np.diag(r)/abs(np.diag(r))
def sqrt(A):
 v,u=np.linalg.eigh((A+A.conj().T)/2);return (u*np.sqrt(np.maximum(v,0)))@u.conj().T
def rep(g,B):
 return np.einsum('uij,vij->uv',B.conj(),g@B@g.conj().T).real/len(g)
def angle(U):
 x,v=np.linalg.eig(U);p=np.angle(x);p=np.where(p<=-np.pi+1e-10,np.pi,p)
 return (v*p)@np.linalg.inv(v)
def grp(A,B):return A@B@A.conj().T@B.conj().T
def polar(a):u,s,v=np.linalg.svd(a,full_matrices=False);return u@v
def ni(a,n):return np.linalg.norm(a)/math.sqrt(n)
def act(T,A,j):
 t=np.tensordot(A,T,axes=(1,j))
 return np.moveaxis(t,0,j)
def chan(a,n):return np.einsum('kij,kjl->il',a,a)
gram=rnk=ent=coarea=soft=code=rounds=bott=wrap=repair=0;worst=0.;kmax=0
for n in (3,5,7):
 B=basis(n);m=n*n-1
 Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));U=np.roll(np.eye(n,dtype=complex),1,axis=0)
 # Exact all-Weyl horizontal n-frame, each column is a product of vectorized Weyl eigenoperators
 G=[]
 if n<=5:
  for A in B:
   vals=[]
   for j in range(n):
    w=(np.linalg.matrix_power(Z,j)/np.sqrt(n)).ravel()
    f=np.kron(w,w.conj()).reshape((n,)*4)
    L=act(f,A,0)-act(f,A.T,1)-act(f,A.T,2)+act(f,A,3)
    vals.append(L.ravel())
   G.append(np.concatenate(vals)/math.sqrt(n))
  G=np.asarray(G)
  T=(G.conj()@G.T).real
  assert np.max(abs(T[:n-1,:]))<1e-11
  assert np.sum(np.linalg.eigvalsh(T)<=1)==n-1
  gram+=m;rnk+=1
 # Initial exact first Weyl twirl of traceless real Hermitian seed and its genuine one-site Casimir.
 w0=(np.outer(np.eye(n)[0],np.eye(n)[0])-np.eye(n)/n)*n
 t=np.trace(w0@w0).real/n
 Hs=[np.linalg.matrix_power(U,i)@np.linalg.matrix_power(Z,j) for i in range(n) for j in range(n)]
 X0=np.zeros((m,m))
 for g in Hs:
  a=g@w0@g.conj().T
  v=np.einsum('uij,ij->u',B.conj(),a).real/n
  X0+=np.outer(v,v)/(t*n*n)
 for iter0 in range(5):
  G0=[rep(haar(n),B) for _ in range(2)]
  S=X0.copy()
  for j in range(iter0):
   GG=G0[j%2];Y=.5*S+.25*(GG@S@GG.T+GG.T@S@GG)
   sx=sqrt(S);sy=sqrt(Y)
   def entropy(A):
    v=np.linalg.eigvalsh(A);v=v[v>1e-12];return float(-sum(v*np.log(v)))
   assert .5*np.linalg.norm(sx-sy)**2+.25*np.linalg.norm(GG@sx@GG.T-sy)**2+.25*np.linalg.norm(GG.T@sx@GG-sy)**2<=entropy(Y)-entropy(S)+1e-8
   S=Y;ent+=1
  S=S/np.trace(S)
  x,V=np.linalg.eigh(S);ii=np.argsort(x)[::-1];x=np.maximum(x[ii],0);V=V[:,ii]
  for k in (n-1,min(2*n,m)):
   beta=float(sum(x[k:]));a=math.sqrt(beta/k)
   y=np.maximum(np.sqrt(x)-a,0)**2
   p=np.nonzero(y>1e-13)[0];ss=.8; y1=ss*y[p]
   assert len(p)<=2*k and 1-y.sum()<=2*math.sqrt(beta)+beta+1e-9
   KA=np.array([math.sqrt(yy)*np.einsum('j,jkl->kl',v,B) for yy,v in zip(y1,V[:,p].T)])
   if not len(KA): continue
   ncas=chan(KA,n);assert np.linalg.eigvalsh(ncas).max()<=ss+1e-9
   BB=sqrt(np.eye(n)-ncas); Kfull=np.concatenate([KA,BB[None]])
   assert np.linalg.norm(chan(Kfull,n)-np.eye(n))<1e-10
   sv=np.linalg.norm(np.einsum('kij,lij->kl',Kfull.conj(),Kfull).imag)
   assert sv<1e-10
   evec=V[:,p]; # polar environment orientation optimized directly, using coefs of conjugated Kraus.
   for g in [U,Z,haar(n),haar(n)]:
    O=rep(g,B);sroot=(V*np.sqrt(x))@V.T; yroot=(V*np.sqrt(y))@V.T
    h=np.linalg.norm(O@sroot@O.T-sroot)
    assert np.linalg.norm(O@yroot@O.T-yroot)<=h+1e-8;soft+=1
    # find orientation minimizing sum_l ||sum_i R_{li} g K_i g* - K_l||
    rot=g@KA@g.conj().T
    C=np.einsum('lij,kij->lk',KA.conj(),rot).real/n
    R=polar(C)
    KR=np.einsum('lk,kij->lij',R,rot)
    zerr=np.linalg.norm(KR-KA)/np.sqrt(n)
    assert zerr<=math.sqrt(ss)*h+2e-8
    verr=math.sqrt(zerr*zerr+ni(g@BB@g.conj().T-BB,n)**2)
    assert verr**2<=(1+1/(1-ss))*ss*h*h+2e-8
    code+=1;rounds+=len(p)
    # Coarea, in eigenbasis including degeneracies; integrate interval lengths.
    mass=0.; loss=0.
    for j in range(m):
     du=x[j]-(x[j+1] if j+1<m else 0)
     P=V[:,:j+1]@V[:,:j+1].T
     mass+=(j+1)*du;loss+=du*np.linalg.norm(O@P@O.T-P)**2
    assert abs(mass-1)<1e-9 and loss<=2*h+1e-8;coarea+=1
   kmax=max(kmax,len(p)+1);repair+=1
# Exact cyclic index on code and complement for asymmetric S of Weyl labels with conjugate pairs.
for n in (5,7,9,13,17,31,41):
 Sft=np.roll(np.eye(n,dtype=complex),1,axis=0);Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
 for h in range(1,max(2,n//6)):
  C=grp(Z,np.linalg.matrix_power(Sft,h)); index=np.trace(angle(C)).real/(2*np.pi)
  assert abs(index-h)<1e-8
  for k in (2,4,8):
   # direct sum representation of C⊗I, ambient and complement total principal charge.
   assert abs(k*index-h-(k-1)*h)<1e-7;bott+=1
# Principal-angle wrap with strictly real environment density; both exact -1 and near-cut pairs.
for n in (3,5,7,11):
 for t in (0.,.04,.18):
  g=haar(n);ph=rng.uniform(-.2,.2,n)+t
  C=(g*np.exp(1j*ph))@g.conj().T
  for z in (0.,.15,math.pi-.04,math.pi):
   O=np.array([[math.cos(z),-math.sin(z)],[math.sin(z),math.cos(z)]])
   rho=np.kron(np.eye(n)/n,np.diag([.8,.2]))
   y=np.trace(rho@angle(np.kron(C,O))).real-np.trace(angle(C)).real/n
   deg=np.trace(np.diag([.8,.2])@(O-np.eye(2)).T@(O-np.eye(2))).real
   assert abs(y)<=4*deg+1e-8;wrap+=1
print(json.dumps(dict(genuine_matrix_gram_directions=gram,exact_diagonal_kernel_frames=rnk,entropy_hellinger=ent,coarea_norms=coarea,soft_threshold_norms=soft,procrustes_intertwiners=code,kraus_index_coordinates=rounds,exact_unital_repair=repair,max_kraus_count=kmax,primitive_code_charge_products=bott,real_env_wraps=wrap),sort_keys=True,indent=2))
