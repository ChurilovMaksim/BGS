import itertools,math,json,numpy as np
from scipy.sparse import csr_matrix,diags,eye
from scipy.sparse.linalg import eigs,spsolve
from scipy.optimize import brentq

def code(ell,r):
 w='1'+'0'*(r-2)+'1';s='0'*r
 return [w+''.join(a)+s for a in itertools.product('01',repeat=ell-2*r) if (w+''.join(a)+s).find(w,1)<0]

def mat(L):
 n=1<<L;rows=np.repeat(np.arange(n),2);cols=np.column_stack((np.arange(n)//2,(1<<(L-1))+np.arange(n)//2)).ravel()
 return csr_matrix((np.full(2*n,.5),(rows,cols)),shape=(n,n))

rng=np.random.default_rng(116);records=[];maxroot=0.;maxinv=0.;maxret=0.
for ell,r,L in [(6,3,7),(8,3,10),(10,4,11)]:
 parent=code(ell,r);assert parent
 for a in parent:
  for b in parent:
   assert all(a[t:]!=b[:ell-t] for t in range(1,ell))
 holes=[i for i in range(1<<L) if format(i,f'0{L}b')[:ell] in parent and rng.random()<.75]
 if not holes:holes=[int(parent[0]+'0'*(L-ell),2)]
 n=1<<L;h=len(holes);T=mat(L);U=np.zeros((n,h));V=np.zeros((h,n));b=rng.uniform(.4,1,h);U[holes,np.arange(h)]=b;V[np.arange(h),holes]=b
 nu=b/n;alpha=np.dot(nu,b);chi=np.zeros(n);chi[holes]=b*b;K=diags(1-chi)@T
 X=U.copy();early=[]
 for t in range(1,L+1):
  X=T@X;M=V@X
  if t<ell:assert np.max(abs(M))<1e-14
  if t<L:early.append(M)
  else:assert np.max(abs(M-np.outer(b,nu)))<1e-14
 def A(z):return np.eye(h)+sum(z**t*early[t-1] for t in range(1,L))
 def d(z):return 1-z+z**L*np.dot(nu,np.linalg.solve(A(z),b))
 root=brentq(d,1,1+3*alpha);lam=1/root
 ev=eigs(K,k=1,which='LM',return_eigenvectors=False)[0]
 assert abs(ev-lam)<1e-10;maxroot=max(maxroot,float(abs(ev-lam)))
 for z in (.3+.2j,.92,1.001+.01j):
  G=np.eye(h)+z*(V@(T@spsolve((eye(n)-z*T).tocsc(),U)))
  formula=A(z)+z**L/(1-z)*np.outer(b,nu)
  err=np.linalg.norm(G-formula);assert err<1e-10;maxinv=max(maxinv,float(err))
  S=np.eye(h)-np.linalg.inv(G);actual=z*V@(T@spsolve((eye(n)-z*K).tocsc(),U))
  err=np.linalg.norm(S-actual);assert err<1e-9;maxinv=max(maxinv,float(err))
 # residue coefficients and actual return at large m
 ar=A(root);up=np.linalg.solve(ar,b);vp=np.linalg.solve(ar.T,nu);dd=(d(root+1e-6)-d(root-1e-6))/2e-6;cc=root**(L-1)/(-dd)
 X=U.copy();m=120
 for j in range(m-1):X=K@X
 ret=V@(T@X);pred=cc*lam**m*np.outer(up,vp)
 err=np.linalg.norm(ret-pred);assert err<1e-9;maxret=max(maxret,float(err))
 records.append(dict(ell=ell,L=L,k=h,alpha=float(alpha),pole=root,escape=float(1-lam)))
# combinatorial code sizes for larger lengths, no pair enumeration needed: prefix/suffix marker condition proves no overlaps.
for ell,r in [(14,4),(18,5),(22,6)]:
 c=code(ell,r);assert c;records.append(dict(ell=ell,marker=r,parent_mass=len(c)/2**ell))
out=dict(finite_cases=3,code_cases=3,max_root_error=maxroot,max_return_inverse_error=maxinv,max_residue_error=maxret,records=records,pass_all=True)
print(json.dumps({k:v for k,v in out.items() if k!='records'},indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')
