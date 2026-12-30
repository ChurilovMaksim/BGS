"""Independent cyclic-partition integer influence, Gram-purity and free-product checks for the all-word result."""
from fractions import Fraction as F
from collections import Counter,defaultdict
import numpy as np,itertools,math,json
rng=np.random.default_rng(411009);C=Counter();M={}
def ck(k,v):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def peak(k,v):M[k]=max(M.get(k,0.),float(v))
def parts(n,a=(0,)):
 if len(a)==n:
  if all(a.count(i)>1 for i in set(a)):yield a
  return
 for j in range(max(a)+2):yield from parts(n,a+(j,))
for n in range(2,11):
 for p in parts(n):
  gap=min(j for i in range(n) for j in range(1,n) if p[i]==p[(i+j)%n])
  for i in range(n):
   if p[i]!=p[(i+gap)%n]:continue
   j=(i+gap)%n;sec=[(i+s)%n for s in range(gap+1)];intc=sec[1:-1]
   ck('minimal-cyclic-arc-component-separation',len({p[x] for x in intc})==len(intc) and all(p[x]!=p[i] for x in intc))
   dep={p[i]:j}
   for h in intc:dep[p[h]]=next(x for x in range(n) if p[x]==p[h] and x not in sec)
   for c in set(p):
    if c not in dep:dep[c]=p.index(c)
   # Complete derivative of all divergence coordinates wrt any chosen free variable.
   for h in intc:
    supp={h,dep[p[h]]}
    ck('true-zero-in-tail-after-two-fresh-labels',supp.intersection(sec)=={h} and i not in supp and j not in supp)
   ck('endpoint-dependent-only-on-same-component',dep[p[i]]==j and all(p[h]!=p[j] for h in intc))
for n in (3,5,7):
 x=np.arange(n);labels=list(itertools.product(range(n),repeat=2));ng=n*n
 W=np.array([np.diag(np.exp(2j*np.pi*a*x/n))@np.roll(np.eye(n),b,axis=0) for a,b in labels])
 f=np.array([sum(np.exp(-np.pi*((a+k*n)**2+(b+l*n)**2)/(2*n)) for k,l in itertools.product(range(-5,6),repeat=2)) for a,b in labels])
 # Use independent exact symplectic characters recovered from the finite projective Weyls themselves.
 ch=np.array([[np.vdot(w,v@w@v.conj().T)/n for w in W] for v in W]);cw=np.linalg.solve(ch.T,f)
 ck('positive-actual-symplectic-Gaussian-dual',np.max(abs(cw.imag))<2e-14 and min(cw.real)>-1e-14)
 def unit():return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
 def coeff(A,B):return np.einsum('eij,dij->ed',W.conj(),A@W@B.conj().T)/n
 def S(A,B):return f@(abs(coeff(A,B))**2)@f/n
 for rep in range(12):
  A=unit();B=unit();Z=unit()
  sm=S(A,B);diag=S(A,A)*S(B,B)
  hd=n*np.sum(cw[:,None]*cw[None,:]*coeff(A,A)*np.conj(coeff(B,B)))
  peak('positive-Fourier-bilinear-identity',abs(hd-sm));ck('mixed-planck-gaussian-CS',abs(hd-sm)<2e-12 and sm<=np.sqrt(diag)+2e-12)
  rows=rng.choice(ng,min(8,ng),replace=False);cols=rng.choice(ng,min(7,ng),replace=False)
  ww=rng.dirichlet(np.ones(len(rows)));vv=rng.dirichlet(np.ones(len(cols)))
  Zs=(A@W[rows]@A.conj().T)[:,None]@(B@W[cols]@B.conj().T)[None,:]@Z
  yy=Zs.reshape((-1,n*n))/np.sqrt(n);mass=np.outer(ww,vv).ravel()
  rho=yy.T@(mass[:,None]*yy.conj());pur=np.vdot(rho,rho).real
  def dif(ids,p):
   d=np.zeros(ng)
   for i,j in itertools.product(range(len(ids)),repeat=2):
    a,b=labels[ids[i]];c,e=labels[ids[j]]
    d[((c-a)%n)*n+(e-b)%n]+=p[i]*p[j]
   return d
  db=dif(rows,ww);dc=dif(cols,vv);V=B.conj().T@A;Aabs=abs(coeff(V,V))**2
  # The distribution of d and -d is symmetric for either pair of identical real weights.
  rhs=dc@Aabs@db; pk=(n*np.max(db/f))*(n*np.max(dc/f))
  peak('independent-operator-Gram-purity',abs(pur-rhs));ck('sharp-N-scaling-and-two-fresh-Gram',abs(pur-rhs)<2e-12 and pur<=pk*S(V,V)/n+2e-12)
  for ir in (1,max(2,n),ng-1):
   inds=rng.choice(ng,ir,replace=False);vec=W[inds].reshape(ir,ng)/np.sqrt(n);P=vec.T@vec.conj()
   massp=np.trace(P@rho).real
   ck('aperture-rank-must-be-operator-space',massp<=np.sqrt(ir*pur)+1e-13)
  # This contamination exactly cancels the random prefix: the Gram purity becomes 1.
  wrongY=np.broadcast_to(Z.reshape(1,ng)/np.sqrt(n),yy.shape);bad=wrongY.T@(mass[:,None]*wrongY.conj())
  ck('adapting-tail-to-selected-labels-can-destroy-purity',np.vdot(bad,bad).real>pur+0.001)
# Exact group algebra oracle for the predicted free boundary, including the remote unitary trick.
def red(w):
 s=[]
 for x in w:
  if s and x==s[-1]:s.pop()
  else:s.append(x)
 return tuple(s)
def mult(u,v):
 w=defaultdict(F)
 for a,x in u.items():
  for b,y in v.items():w[red(a+b)]+=x*y
 return w
P={():F(1,2),(0,):F(1,2)};Q={():F(1,2),(1,):F(1,2)};J=mult(mult(P,Q),P);pr={():F(1)}
for j in range(1,27):
 pr=mult(pr,J);ck('exact-free-product-half-arc-moments',pr[()]==F(math.comb(2*j,j),2*4**j))
for k in (-5,-1,1,7):
 for L in (2,4,8):
  jj=[(max(abs(k),1)+1)*j*4+50 for j in range(L)]
  for it in range(38):
   x=red(tuple(map(int,rng.integers(0,5,rng.integers(0,20)))))
   y={j:red((j,)+x+(j+k,)) for j in jj}
   ck('remote-balanced-terms-orthogonal-exactly',sum(red(tuple(reversed(y[i]))+y[j])==() for i in jj for j in jj)==L)
print(json.dumps({'source':'ab222a076cecfe282120334c1c44cd0ed246901a3367a308ffa1d062f97e7843','controls':dict(C),'residual':M,'scope':'adversarial finite exact/computational checks; not verification of the full asymptotic Egorov or BGS'},sort_keys=True,indent=2))
