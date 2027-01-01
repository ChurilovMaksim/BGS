import itertools, math,json
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(907151)

def cyc(p):
 seen=set();cs=[]
 for i in range(len(p)):
  if i not in seen:
   a=[];j=i
   while j not in seen:seen.add(j);a.append(j);j=p[j]
   cs.append(a)
 return cs

def poly(cs,d,J):
 out=np.zeros(J+1,dtype=object);out[0]=1
 for c in cs:
  L=sum(d[i] for i in c);a=np.array([0]+[math.comb(L,j) if j<=L else 0 for j in range(1,J+1)],dtype=object)
  out=np.convolve(out,a)[:J+1]
 return np.array(out,dtype=float)

def subs(n,r):return list(itertools.combinations(range(n),r))
def ext(A,r):
 if r==0:return np.ones((1,1))
 return np.array([[np.linalg.det(A[np.ix_(i,j)]) for j in subs(A.shape[1],r)] for i in subs(A.shape[0],r)])
def u_wedge_basis(u,Q,r):
 if r==0:return u[:,None]
 return np.array([[np.linalg.det(np.column_stack([u,Q[:,j]])[list(i),:]) for j in subs(Q.shape[1],r)] for i in subs(Q.shape[0],r+1)])
def star(n,r):
 row={i:j for j,i in enumerate(subs(n,n-r))};M=np.zeros((len(row),len(subs(n,r))))
 for col,I in enumerate(subs(n,r)):
  J=tuple(j for j in range(n) if j not in I);sgn=(-1)**sum(i>j for i in I for j in J);M[row[J],col]=sgn
 return M

def hooks(Z,k):
 h=[F(1)];e=[F(1)]
 for n in range(1,k+1):
  h.append(sum(F(Z[i])*h[n-i] for i in range(1,n+1))/n)
  e.append(sum(F((-1)**(i-1)*Z[i])*e[n-i] for i in range(1,n+1))/n)
 return [float(sum((-1)**j*h[k-r+j] *e[r-j] for j in range(r+1))) for r in range(k)]
res=[]
for k in (3,4,5):
 for d in (np.arange(2,k+2),rng.integers(1,8,size=k)):
  Z=[0,0,-1,2,-1,-1,2];P=list(itertools.permutations(range(k)));idx={p:i for i,p in enumerate(P)}
  pols=[poly(cyc(p),d,3) for p in P]
  comp=np.zeros((4,4))
  for i,sig in enumerate(P):
   inv=np.argsort(sig)
   for j,tau in enumerate(P):
    rel=tuple(inv[t] for t in tau);f=math.prod(Z[len(c)] for c in cyc(rel))
    comp+=f*np.outer(pols[i],pols[j])/math.factorial(k)
  u=np.ones(k)/np.sqrt(k);Q=np.linalg.qr(np.column_stack([u,np.eye(k)[:,:k-1]]))[0][:,1:]
  mats=[];direct=np.zeros((4,4)); h=hooks(Z,k); maxerr=0
  for r in range(k):
   Lr=ext(Q,r); Jr=u_wedge_basis(u,Q,r)
   def M(T):return Lr.T@np.diag([T**sum(d[i] for i in I) for I in subs(k,r)])@Lr-Jr.T@np.diag([T**sum(d[i] for i in I) for I in subs(k,r+1)])@Jr
   # Direct coefficient matrices.
   mm=[]
   for j in range(4):
    diag0=[math.comb(sum(d[i] for i in I),j) if sum(d[i] for i in I)>=j else 0 for I in subs(k,r)]
    diag1=[math.comb(sum(d[i] for i in I),j) if sum(d[i] for i in I)>=j else 0 for I in subs(k,r+1)]
    mm.append(Lr.T@np.diag(diag0)@Lr-Jr.T@np.diag(diag1)@Jr)
    if j:
     assert np.linalg.norm(mm[-1],2)<=8*max(d)**j*(r+1)**(j-1)
   mats.append(mm)
   dr=math.comb(k-1,r)
   for j in range(4):
    for l in range(4):direct[j,l]+=math.factorial(k)*h[k-1-r]/dr**2*np.trace(mm[j]@mm[l].T)
   for T in (0.8,1.15):
    X=np.diag(T**d);A=Q.T@X@Q;b=Q.T@X@u;c=u@X@u
    A_r=ext(A,r)
    if r:
     Wr=u_wedge_basis(b,np.eye(k-1),r-1)
     F1=(1-c)*A_r+Wr@ext(A,r-1)@Wr.T
    else:F1=(1-c)*A_r
    # explicit direct matrix from compressions
    Md=Lr.T@np.diag([T**sum(d[i] for i in I) for I in subs(k,r)])@Lr-Jr.T@np.diag([T**sum(d[i] for i in I) for I in subs(k,r+1)])@Jr
    err=np.max(abs(F1-Md));maxerr=max(err,maxerr);assert err<1e-8
    r2=k-1-r;L2=ext(Q,r2);J2=u_wedge_basis(u,Q,r2)
    Mc=L2.T@np.diag([T**sum(d[i] for i in I) for I in subs(k,r2)])@L2-J2.T@np.diag([T**sum(d[i] for i in I) for I in subs(k,r2+1)])@J2
    Ti=1/T; M_inv=Lr.T@np.diag([Ti**sum(d[i] for i in I) for I in subs(k,r)])@Lr-Jr.T@np.diag([Ti**sum(d[i] for i in I) for I in subs(k,r+1)])@Jr
    H=star(k-1,r);er=np.max(abs(Mc+T**sum(d)*H@M_inv@H.T));maxerr=max(er,maxerr);assert er<2e-8,(k,d,r,T,er)
  err=np.max(abs(comp-direct));assert err<1e-6*(1+np.max(abs(comp))),(k,d,err)
  res.append(dict(k=k,d=d.tolist(),class_error=float(err),wedge_hodge_error=float(maxerr),base11=float(comp[1,1])))
with open('verify_both_shore_sign_preserving_hook_compensation.json','w') as f:json.dump({'status':'PASS','cases':res,'coefficient_checks':len(res)*16},f,indent=2)
