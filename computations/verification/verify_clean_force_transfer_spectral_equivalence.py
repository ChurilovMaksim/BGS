#!/usr/bin/env python3
"""Independent-from-prose finite identities, physical matrices and adversarial checks.
Not an estimate of the astronomical literal asymptotic threshold."""
if not __debug__:
 raise RuntimeError('Optimized mode is forbidden: scientific checks must run normally.')
import itertools, json, math
from collections import defaultdict
import mpmath as mp
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.linalg import eigvals,schur

def ck(p,why):
 if not p:raise RuntimeError(why)
def ctr(x,n):return (x+n//2)%n-n//2

def physical(n,t):
 z=lambda k:mp.exp(2j*mp.pi*(int(k)%n)/n)
 coeff=defaultdict(lambda:mp.mpf(0));p=defaultdict(lambda:mp.mpf(0))
 for k,v in [(0,1),(7,-mp.mpf('.5')),(-7,-mp.mpf('.5'))]:
  for h,w in [(0,1),(-1,mp.mpf('.5')),(1,mp.mpf('.5'))]:p[k+h]+=v*w
 coeff[7,0]+=mp.mpf('.5');coeff[-7,0]+=mp.mpf('.5');coeff[0,0]-=mp.mpf('.1')
 for k,v in p.items():
  coeff[k,0]+=v/10;coeff[k+1,0]+=v/(200j);coeff[k-1,0]-=v/(200j)
  coeff[k,1]+=v*(-3-4j)/(5*200);coeff[k,-1]+=v*(-3+4j)/(5*200)
 ck(sum(abs(v) for v in coeff.values())<=mp.mpf(79)/50 and all(abs(k)+abs(l)<=9 for k,l in coeff),'true table cutoff')
 A=mp.matrix(n);M=mp.matrix(n);i2=pow(2,-1,n);i8=pow(8,-1,n)
 for (k,l),w in coeff.items():
  for u in range(n):A[u,(u+l)%n]+=w*z(k*(u+i2*l))
 for v,u in itertools.product(range(n),repeat=2):M[v,u]=z(-i8*(3*v*v-2*u*v+3*u*u))/mp.sqrt(n)
 ck(mp.norm(A-A.H)<mp.mpf('1e-123'),'actual generator selfadjoint')
 U=mp.expm(1j*n*t*A)*M;ck(mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-122'),'physical unitary')
 Fr=[mp.matrix([[z(k*(u+i2*b))/mp.sqrt(n) for k in range(n)] for u in range(n)]) for b in range(n)]
 def weyl(X):
  Q=mp.matrix(n*n)
  for b,l in itertools.product(range(n),repeat=2):
   K=mp.matrix([[X[v,u]*mp.conj(X[(v+l)%n,(u+b)%n]) for u in range(n)] for v in range(n)])
   Y=Fr[l].H*K*Fr[b]
   for s,k in itertools.product(range(n),repeat=2):Q[l*n+s,b*n+k]=Y[s,k]
  return Q
 return U,M,weyl(U),weyl(M)

def transfer(A,n,r,eps=None):
 # full dense only at small n
 t=n*n;m=n*t;Y=np.zeros((m,m),complex);C=np.zeros((t,m),complex);J=np.zeros((m,t),complex)
 for a in range(n):C[:,a*t:(a+1)*t]=np.eye(t)
 for i,j in itertools.product(range(t),repeat=2):
  b,k=divmod(j,n);l,s=divmod(i,n)
  if eps is not None and max(abs(ctr(s-3*k-2*b,n)),abs(ctr(l-4*k-3*b,n)))>eps:continue
  J[b*t+i,j]=A[i,j]
  for a in range(n):
   if abs(ctr(6*b-a-l,n))<=r:Y[b*t+i,a*t+j]=A[i,j]
 return Y,J,C

def check_actual(n,t):
 U,_,Qm,QM=physical(n,mp.mpf(t));p=n*n;Q0m=mp.matrix(p);bad=mp.mpf(0);bare=mp.mpf(0)
 for j in range(p):
  b,k=divmod(j,n);i=((4*k+3*b)%n)*n+(3*k+2*b)%n;Q0m[i,j]=Qm[i,j]
  ck(abs(abs(QM[i,j])-1)<mp.mpf('1e-123'),'true bare orientation T')
  for l in range(p):
   if l==i:continue
   bad=max(bad,abs(Qm[l,j]));bare=max(bare,abs(QM[l,j]))
 ck(bare<mp.mpf('1e-123'),'genuine bare one-edge support')
 if t=='1e-80':ck(mp.mpf(t)*mp.mpf('0.01')<bad<20*n*mp.mpf(t),'literal true kick detected above quadrature precision')
 Q=np.array(Qm.tolist(),complex);Q0=np.array(Q0m.tolist(),complex);u=np.array(U.tolist(),complex)
 L,_,_=transfer(Q,n,0);L0,J,C=transfer(Q0,n,0);P=J@np.linalg.matrix_power(np.linalg.inv(Q0),2)@C@L0
 I=np.eye(n**3);q=lambda A:np.linalg.norm(A,ord='fro')
 tests=[q(C@J-Q0),q(L0@J-J@Q0),q(L0@L0-J@C@L0),q(P@P-P),q(L0@P-P@L0),q((L0@L0)@(I-P)),q(P@J-J)]
 ck(max(tests)<2e-12,'seven exact-memory matrix identities')
 ck(q(L0-J@C)>1,'negative: initial memory gate is not dispensable')
 zz=.5+0j;R=np.linalg.inv(zz*I-L0);Rh=I/zz+L0/zz**2+J@np.linalg.solve(zz*np.eye(p)-Q0,C@L0)/zz**2
 ck(q(R-Rh)<2e-11,'full nonnormal resolvent')
 paths=0
 for m in [1,2,3,4]:
  weight={x:math.prod(u[x[j],x[(j+1)%m]] for j in range(m)) for x in itertools.product(range(n),repeat=m)}
  acc=0j;count=0
  for d in itertools.product(range(n),repeat=m):
   if any((6*d[j]-d[j-1]-d[(j+1)%m])%n for j in range(m)):continue
   acc+=sum(w*np.conj(weight[tuple((x[i]+d[i])%n for i in range(m))]) for x,w in weight.items());count+=len(weight)
  ck(abs(acc-np.trace(np.linalg.matrix_power(L,m)))<5e-12,'exact cyclic signed position enumeration incl m=1,2')
  paths+=count
 ck(q(Q.conj().T@Q-np.eye(p))<3e-13,'true unitary Weyl')
 fast=np.linalg.eigvals(L0);idx=np.argsort(np.abs(fast));slow=fast[idx[-p:]];rest=fast[idx[:-p]]
 a,b=linear_sum_assignment(np.abs(slow[:,None]-np.linalg.eigvals(Q0)[None,:]))
 ck(max(np.abs(slow[a]-np.linalg.eigvals(Q0)[b]))<2e-7 and max(abs(rest))<3e-7,'nontrivial zero-root multiplicity index-two')
 z=eigvals(u);gaps=(z[:,None]*z[None,:].conj()).flatten();zq=eigvals(Q)
 a,b=linear_sum_assignment(abs(zq[:,None]-gaps[None,:]))
 ck(max(abs(zq[a]-gaps[b]))<3e-13,'physical whole pair-gap multiset')
 # Physical scalar-memory reducing branch exactly, with no silent projection of all diagonal eigenmatrix units.
 scal=[j*p for j in range(n)];other=list(set(range(p*n))-set(scal));E=L[np.ix_(scal,scal)]
 ck(q(L[np.ix_(scal,other)])+q(L[np.ix_(other,scal)])<1e-95 and q(E@E-E)<1e-95 and abs(np.trace(E)-1)<1e-95,'scalar lane rank one')
 fast,true_vec,dim=schur(L,output='complex',sort=lambda x:abs(x)<.5)
 ck(dim==n**3-n**2,'true small-coupling Riesz split dimension')
 return {'n':n,'t':t,'literal_or_stress_tail':mp.nstr(bad,6),'raw_kept_pair_paths':paths,'dimension':[p,n**3-p],'native_resolvent_and_split_tests':len(tests)+3}

def wrapped_algebra():
 rng=np.random.default_rng(202612286);cases=[];guards=0
 for n in [19,23,27,41,49]:
  p=n*n;cols=np.arange(p);bs=cols//n;ks=cols%n;shifts=[(0,0),(1,0),(-1,-1),(0,1),(1,1)]
  edges=[];wid=8
  for h,l in shifts:
   out=((4*ks+3*bs+l)%n)*n+(3*ks+2*bs+h)%n
   ww=1+rng.integers(-2,3,p);edges.append((out,ww))
  def Q(x):
   y=np.zeros(p,dtype=np.int64)
   for out,w in edges:np.add.at(y,out,w*x)
   return y
  def J(x):
   y=np.zeros((n,p),dtype=np.int64)
   for out,w in edges:np.add.at(y,(bs,out),w*x)
   return y
  def L(v,mask=True):
   y=np.zeros((n,p),dtype=np.int64)
   for out,w in edges:
    l=out//n;centre=(6*bs-l)%n
    vals=sum(v[(centre+a)%n,cols] for a in range(-wid,wid+1)) if mask else v.sum(axis=0)
    np.add.at(y,(bs,out),w*vals)
   return y
  wrapped=0
  for i,(h,l) in enumerate(shifts):
   y0,y1=3*ks+2*bs+h,4*ks+3*bs+l;u,v=y0%n,y1%n
   for hh,ll in shifts:
    w=(4*u+3*v+ll)%n;res=ctr(w-6*v+bs,n)
    ck(np.all(res==4*h-3*l+ll) and max(abs(res))<=wid,'every cyclic innovation and exact sign')
    wrapped+=int(np.sum((y0>=n)|(y1>=n)));guards+=p
  for rep in range(5):
   x=rng.integers(-4,5,p);v=rng.integers(-4,5,(n,p));first=L(v)
   ck(np.array_equal(J(x).sum(axis=0),Q(x)),'exact C J');ck(np.array_equal(L(J(x)),J(Q(x))),'exact wrapped L J')
   ck(np.array_equal(L(first),J(first.sum(axis=0))),'exact two-step with signed multi-innovation L0')
   ck(not np.array_equal(first,L(v,False)),'first-mask inconsistency')
  cases.append({'n':n,'multi_innovation_edges':p*len(edges),'wraps':wrapped,'signed_int_random_probes':5})
 return cases,guards

def adversary():
 # A much narrower force mask does not follow from near edges merely from hyperbolicity.
 n=31;p=n*n;alpha=(7,2);e=(1,-1);f=(0,1)
 beta=((3*alpha[0]+2*alpha[1]+e[0])%n,(4*alpha[0]+3*alpha[1]+e[1])%n)
 gam=((3*beta[0]+2*beta[1]+f[0])%n,(4*beta[0]+3*beta[1]+f[1])%n)
 d=ctr(gam[1]-6*beta[1]+alpha[1],n);ck(d==8,'strict actual factor eight boundary')
 # Small perturbation of a large Jordan block can make naive root-by-root Bauer-Fike fail.
 # Exact algebraic identity for the 2-step exception used here: [[0,1],[e,0]]^2=eI.
 x=np.array([[0,1],[1e-6,0]]);ck(np.max(abs(x@x-1e-6*np.eye(2)))==0 and max(abs(eigvals(x)))>5e-4,'nilpotence-index loss matters')
 return ['Two permitted innovations can produce force exactly 8 centered units; narrower aperture is false.',
         'Arbitrary starting memory fails the hard first mask, so L0 != JC even in true bare case.',
         'Nonnormal nilpotent index-two roots can move as sqrt(error); no fast linear perturbation claim.']
def main():
 mp.mp.dps=145
 rows=[check_actual(n,t) for n,t in [(3,'1e-80'),(5,'1e-80'),(3,'.0031'),(5,'.0017')]]
 algebra,g=wrapped_algebra()
 ck(2*mp.e*mp.mpf(79)/50*9/1000 <mp.mpf('.08'),'true literal exponential tail margin')
 print(json.dumps({'result':'PASS','reviewed_source_sha256':'0499fd0837f0a418a1da945ac9b7522260938764051b22de122fccb8ae8c126d','true_signed_physical':rows,'integer_multi_edge_signed_lift':algebra,'exact_double_innovation_guards':g,'counterexamples':adversary(),'scope':'Finite native/quasi-band checks only, no empirical claim about N beyond the literal asymptotic threshold.'},indent=2,sort_keys=True))
if __name__=='__main__':main()
