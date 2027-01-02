import json, math, itertools, random
import numpy as np
import sympy as sp
rng=random.Random(20270102); rg=np.random.default_rng(20270102)
J=sp.Matrix([[0,1],[-1,0]]); I=sp.eye(2)
# General exact noncommuting block quotient and Hessian symmetry signs.
exact=0; near=0; max_sig_gap=0.
for q in range(2,8):
 for rep in range(8):
  As=[]
  for i in range(q):
   # determinant 1, noncommuting; avoid eigenvalue 1 and singular product.
   a,b=rng.choice([1,2,-1,-2,3]),rng.choice([1,2,-1,-2,3]); A=sp.Matrix([[1+a*b,a],[b,1]])
   As.append(A)
  prod=sp.eye(2)
  for A in As:prod=A*prod
  if (prod-I).det()==0:continue
  Ss=[(A-I).inv() for A in As]
  # derivative matrix map from independent Fourier labels to cumulative gaps.
  cols=[]
  for j in range(2*(q-1)):
   xis=[sp.Matrix([int(2*i==j),int(2*i+1==j)]) for i in range(q-1)]
   xis.append(-sum(xis,sp.zeros(2,1)));vs=[J*x for x in xis];dx=[S*v for S,v in zip(Ss,vs)]
   gaps=[As[i]*dx[i]-dx[(i+1)%q] for i in range(q)]
   cum=[sum(gaps[i:q-1],sp.zeros(2,1)) for i in range(q-1)]
   cols.append(sp.Matrix.vstack(*cum))
  H=sp.Matrix.hstack(*cols)
  if H!=H.T:raise ArithmeticError(('H symmetry',q,H))
  quotient=abs((prod-I).det()/sp.prod((A-I).det() for A in As))
  if abs(H.det())!=quotient:raise ArithmeticError(('det quotient',q,H.det(),quotient))
  exact+=1
 for rep in range(4):
  # Near-bare diagonal symplectic periods, optionally tiny real conjugacy.
  As=[]
  for i in range(q):
   phi=.0001*rg.normal(); R=np.array([[np.cos(phi),-np.sin(phi)],[np.sin(phi),np.cos(phi)]])
   lam=4+rg.uniform(1,8);As.append(R@np.diag([lam,1/lam])@R.T)
  Ss=[np.linalg.inv(A-np.eye(2)) for A in As]; Jn=np.array(J,float); cols=[]
  for j in range(2*(q-1)):
   xi=np.eye(2*(q-1))[:,j].reshape(q-1,2);xis=np.vstack([xi,-xi.sum(0)]);vs=xis@Jn.T;dx=[S@v for S,v in zip(Ss,vs)]
   gaps=np.array([As[i]@dx[i]-dx[(i+1)%q] for i in range(q)]);cols.append(np.concatenate([gaps[i:q-1].sum(0) for i in range(q-1)]))
  H=np.array(cols).T
  if np.max(np.abs(H-H.T))>1e-12:raise ArithmeticError(('near symmetry',q))
  eig=np.linalg.eigvalsh(H);gap=np.min(np.abs(eig));
  if (eig>0).sum()!=q-1 or (eig<0).sum()!=q-1:raise ArithmeticError(('signature',q,eig))
  max_sig_gap=max(max_sig_gap,float(gap));near+=1
# Exact finite Weyl sewing in the negative ordinary cocycle convention.
def W(N,k):
 a,b=k; S=np.roll(np.eye(N,dtype=complex),a,axis=0);D=np.diag(np.exp(2j*np.pi*b*np.arange(N)/N));return np.exp(-1j*np.pi*a*b/N)*D@S
weyl=0;max_werr=0.;fold=0
for N in (3,5,7):
 for rep in range(12):
  u=tuple(rng.randrange(-2*N,2*N) for _ in range(2));v=tuple(rng.randrange(-2*N,2*N) for _ in range(2));sig=u[0]*v[1]-u[1]*v[0];uv=tuple(a+b for a,b in zip(u,v))
  err=np.linalg.norm(W(N,u)@W(N,v)-np.exp(-1j*np.pi*sig/N)*W(N,uv))
  if err>1e-11:raise ArithmeticError(('cocycle',N,u,v,err))
  fold+=1
 for q in range(2,6):
  if N**(2*(q-1))>20000:continue
  As=[(rg.normal(size=(N,N))+1j*rg.normal(size=(N,N)))/math.sqrt(2*N) for _ in range(q)]
  prod=np.eye(N,dtype=complex)
  for A in As:prod=A@prod
  lhs=np.trace(prod);labels=list(itertools.product(range(N),repeat=2));coefs=[{k:np.trace(W(N,k)@A) for k in labels} for A in As];rhs=0j
  for ks in itertools.product(labels,repeat=q-1):
   last=tuple(-sum(k[j] for k in ks) for j in range(2));sig=sum(a[0]*b[1]-a[1]*b[0] for i,a in enumerate(ks) for b in ks[i+1:]);lastrep=tuple(k%N for k in last)
   # exact ordinary sign for simultaneous integer shift, computed via matrix symmetry
   fac=np.trace(W(N,last)@W(N,lastrep).conj().T)/N
   term=np.exp(1j*np.pi*sig/N)*fac*coefs[-1][lastrep]
   for i,k in enumerate(ks):term*=coefs[i][k]
   rhs+=term
  rhs/=N**(q-1);err=abs(rhs-lhs)
  if err>3e-10:raise ArithmeticError(('sewing',N,q,err))
  weyl+=1;max_werr=max(max_werr,float(err))
print(json.dumps(dict(noncommuting_exact_determinant_and_Hessian_checks=exact,near_bare_signature_checks=near,ordinary_cocycle_checks=fold,full_multicycle_Weyl_sewing_checks=weyl,max_sewing_error=max_werr,max_min_absolute_eigenvalue=max_sig_gap),sort_keys=True,indent=2))
