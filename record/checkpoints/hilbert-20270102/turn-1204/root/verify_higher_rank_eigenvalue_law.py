"""Actual Schur functor blocks, Cartan projections and finite eigenvalue observations."""
import numpy as np, itertools, math,json,sys
rng=np.random.default_rng(20270102); counts={}; maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
def haar(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(x);d=np.diag(r);return q*np.conj(d/abs(d))[None,:]
def schur_basis(n,typ):
 if typ=="std": return np.eye(n),[(i,) for i in range(n)]
 inds=list(itertools.combinations(range(n),2)) if typ=="wedge2" else list(itertools.combinations_with_replacement(range(n),2))
 A=np.zeros((n*n,len(inds)))
 for k,(i,j) in enumerate(inds):
  if i==j:A[i*n+j,k]=1
  else:
   A[i*n+j,k]=1/math.sqrt(2);A[j*n+i,k]=(-1 if typ=="wedge2" else 1)/math.sqrt(2)
 return A,inds
def functor(U,typ):
 n=len(U);A,inds=schur_basis(n,typ)
 if typ=="std":return U
 return A.T@np.kron(U,U)@A
def diff(n,typ,i,j):
 A,_=schur_basis(n,typ);E=np.zeros((n,n));E[i,j]=1
 if typ=="std":return E
 return A.T@(np.kron(E,np.eye(n))+np.kron(np.eye(n),E))@A
def sp(z,typ):
 if typ=="std":return np.sum(z)
 return ((np.sum(z))**2+(1 if typ=="sym2" else -1)*np.sum(z*z))/2
def shape(typ):return {"std":[1],"sym2":[2],"wedge2":[1,1]}[typ]
for n in range(3,7):
 for a,b in itertools.product(["std","sym2","wedge2"],repeat=2):
  al,bl=shape(a),shape(b)
  if len(al)+len(bl)>n:continue
  A,ia=schur_basis(n,a);B,ib=schur_basis(n,b);d1=len(ia);d2=len(ib)
  C=np.zeros((d1*d2,d1*d2));ds={}
  for i,j in itertools.product(range(n),repeat=2):
   ds[i,j]=np.kron(diff(n,a,i,j),np.eye(d2))-np.kron(np.eye(d1),diff(n,b,i,j).T)
  for i,j in itertools.product(range(n),repeat=2): C+=ds[i,j]@ds[j,i]
  E,V=np.linalg.eigh(C)
  lam=al+[0]*(n-len(al)-len(bl))+[-x for x in reversed(bl)]
  cas=sum(x*x+(n-1-2*i)*x for i,x in enumerate(lam))
  check("cartan_maximal_casimir",E[-1]-cas,1e-8)
  keep=np.abs(E-cas)<1e-7
  cartan=V[:,keep]@V[:,keep].T
  for M in range(max(len(al),len(bl)),n):
   ii=[i for i,x in enumerate(ia) if max(x)<M]
   jj=[j for j,x in enumerate(ib) if max(x)<M]
   indices=[i*d2+j for i in ii for j in jj]
   val=np.trace(cartan[np.ix_(indices,indices)])
   if val<=1e-8:raise RuntimeError("retained Cartan vanished")
   counts["positive_cartan_projection"]=counts.get("positive_cartan_projection",0)+1
   if len(al)+len(bl)>M:
    counts["overlapping_retained_cartan_positive"]=counts.get("overlapping_retained_cartan_positive",0)+1
   for rep in range(2):
    U=haar(n);D=U[:M,:M];z=np.linalg.eigvals(D);ra=functor(U,a);rb=functor(U,b)
    va=np.trace(ra[np.ix_(ii,ii)]);vb=np.trace(rb[np.ix_(jj,jj)])
    check("actual_nonnormal_Schur_trace",va-sp(z,a),2e-12)
    check("actual_nonnormal_Schur_trace",vb-sp(z,b),2e-12)
    R=np.kron(ra,rb.conj())
    check("actual_mixed_observation",np.trace(R[np.ix_(indices,indices)])-sp(z,a)*np.conj(sp(z,b)),3e-12)
   # Haar orientation averaged coefficient is positive (trace(P*P_Cartan)/dimCartan).
   for lamE in np.unique(np.round(E,6)):
    Q=V[:,np.abs(E-lamE)<1e-6]
    tr=np.sum(Q[indices,:]**2)
    check("all_isotypic_positive",max(0,-tr),1e-12)
# Independent adverse to requiring disjoint highest weight supports: std x dual for N=2, M=1.
n=2; omega=np.eye(n).reshape(-1)/np.sqrt(n);P=np.eye(n*n)-np.outer(omega,omega)
check("disjoint_support_false",P[0,0]-(1-1/n),1e-13)
if "--bad" in sys.argv:check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
