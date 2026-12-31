if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Independent constructions of the actual finite compatible-character metaplectic maps, a chronological lift, and sparse cyclic vacuum calendars. Small exact-model controls, not finite Heisenberg evidence for the asymptotic estimate."""
import numpy as np, itertools as it, math,json
from collections import Counter
cc=Counter();mx={}; rng=np.random.default_rng(62504301)
def ck(v,k):
 if not v:raise AssertionError(k)
 cc[k]+=1
def near(x,y,k,tol=3e-10):
 r=float(np.max(abs(np.asarray(x)-np.asarray(y))));mx[k]=max(mx.get(k,0.),r);ck(r<tol*(1+np.max(abs(np.asarray(y)))),k)
T=np.array([[3,4],[2,3]],dtype=int)
TiT=np.array([[3,-2],[-4,3]],dtype=int)
def det2(A):return int(A[0,0]*A[1,1]-A[0,1]*A[1,0])
def adj(A):return np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]],dtype=int)
def fix(m):
 A=np.linalg.matrix_power(T.T,m)-np.eye(2,dtype=int); h=abs(det2(A))
 a=adj(A);b=a[:,0];c=a[:,1]
 S={(0,0)};tail=[(0,0)]
 while tail:
  x=tail.pop()
  for inc in (b,c):
   z=tuple((np.array(x)+inc)%h)
   if z not in S:S.add(z);tail.append(z)
 ck(len(S)==h,'full-compatible-character-group-no-independent-dates')
 return [np.array(x,dtype=int) for x in sorted(S)],h
D=[(0,0),(1,0),(0,1)];one={(0,0):1+0j}
C={(0,0):1.012-.006j,(1,0):.013+.015j,(0,1):-.011+.004j}
def weyl(n,h,v):
 a,b=v;j=np.arange(n);X=np.roll(np.eye(n,dtype=complex),a,axis=0);Z=np.diag(np.exp(2j*np.pi*b*j/n))
 return np.exp(1j*np.pi*(a*b+2*np.dot(h,v))/n)*X@Z
def step(n,hs,hn):
 A=[]
 for j in (0,1):
  v=np.eye(2,dtype=int)[:,j]
  W=weyl(n,hs,v);V=weyl(n,hn,T@v)
  A.append(np.kron(W.T,np.eye(n))-np.kron(np.eye(n),V))
 _,s,y=np.linalg.svd(np.vstack(A),full_matrices=False)
 U=y[-1].conj().reshape(n,n,order='F')*math.sqrt(n)
 near(U.conj().T@U,np.eye(n),'actual-bare-metaplectic-fibre-intertwiner')
 for v in [(1,0),(0,1),(2,-1)]:
  near(U@weyl(n,hs,v),weyl(n,hn,T@v)@U,'finite-true-Weyl-moving-character-intertwining')
 return U
def mult(n,theta,c):return sum(u*weyl(n,theta,np.array(v,dtype=int)) for v,u in c.items())
def sg(x,y):return int(x[0]*y[1]-x[1]*y[0])
def closed(n,m,cl,cr):
 P=np.linalg.matrix_power(T,m);A=np.eye(2,dtype=int)-P;den=det2(A);z=0j
 items=[(np.array(a),np.array(b),ca*np.conj(cb)) for a,ca in cl.items() for b,cb in cr.items()]
 for word in it.product(items,repeat=m):
  rhs=np.zeros(2,dtype=int)
  for a,b,q in word:rhs=T@rhs+a-b
  Y=adj(A)@rhs
  if np.any(Y%den):continue
  x=Y//den;v=x.copy();c=1
  for a,b,q in word:
   w=T@v;c*=q*np.exp(-1j*np.pi*(sg(a,w)+sg(a+w,-b))/n);v=w+a-b
  ck(np.array_equal(v,x),'exact-closed-integer-history-rebase')
  z+=c
 return z
for n in (3,5):
 for m in (1,2,3):
  S,h=fix(m); lut={tuple(k):step(n,k/h,(TiT@k%h)/h) for k in S}
  results=[]; un=[];bad=[]
  for k in S:
   M=np.eye(n,dtype=complex);M0=M.copy();Mw=M.copy();c=k.copy()
   for _ in range(m):
    U=lut[tuple(c)];c=TiT@c%h; M=mult(n,c/h,C)@U@M;M0=U@M0;Mw=mult(n,np.zeros(2),C)@U@Mw
   results.append(np.trace(M));un.append(np.trace(M0));bad.append(np.trace(Mw))
  u=np.array(results);v=np.array(un)
  for x,y,cl,cr in [(u,u,C,C),(u,v,C,one),(v,v,one,one)]:
   near(np.mean(x*y.conj()),closed(n,m,cl,cr),'direct-compatible-physical-traces-vs-closed-cover-chronology')
  a=np.mean(abs(u-v)**2)
  near(a,closed(n,m,C,C)-2*np.real(closed(n,m,C,one))+closed(n,m,one,one),'both-true-shores-nonlinear-difference')
  if abs(a-np.mean(abs(np.array(bad)-v)**2))>1e-8:cc['wrong-frozen-Bloch-character-witness']+=1
# Exact cyclic marked calendar vs product after true vacuum nilpotent-return blanks.
for n in (3,5):
 S=np.zeros((n,n),dtype=complex);S[0,0]=1
 for j in range(1,n-1):S[j+1,j]=.6j
 P=np.zeros_like(S);P[0,0]=1; K=n
 for trial in range(3):
  D=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))*.001;D[0,0]=0.0003*(1+1j)
  for m in range(3,10):
   total=0j
   for choice in it.product((0,1),repeat=m):
    y=np.eye(n,dtype=complex)
    for act in choice:y=(D if act else S)@y
    z=np.trace(y);total+=z
    dates=np.flatnonzero(choice)
    if not len(dates):continue
    gaps=[int((dates[(u+1)%len(dates)]-dates[u]-1)%m) for u in range(len(dates))]
    if max(gaps)<K-1:continue
    j=next(i for i,v in enumerate(gaps) if v>=K-1);q=1+0j;b=D
    for t0 in range(1,len(gaps)+1):
     v=gaps[(j+t0)%len(gaps)]
     if v>=K-1:q*=b[0,0];b=D
     else:b=D@np.linalg.matrix_power(S,v)@b
    near(q,z,'full-noncommuting-cyclic-cluster-factors-on-all-calendars')
   near(total,np.trace(np.linalg.matrix_power(S+D,m)),'every-calendar-exact-total')
# Dominating true nonnormal Gabor multiplier by positive real multiplier.
for n in (3,5,7,9):
 j=np.arange(n);g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-4,5));g/=np.linalg.norm(g)
 ws=[weyl(n,np.zeros(2),v)@g for v in it.product(range(n),repeat=2)]
 E=np.array([np.outer(w,w.conj())/n for w in ws]);z=(rng.normal(size=n*n)+1j*rng.normal(size=n*n))/np.sqrt(2)
 for t in (.001,.02,.1,.5,1.3):
  B=np.einsum('x,xij->ij',np.exp(t*z),E);Bplus=np.einsum('x,xij->ij',np.exp(t*z.real),E)
  ck(np.linalg.norm(B,2)<=np.linalg.norm(Bplus,2)+2e-12,'positive-multiplier-dominates-true-nonnormal-one')
  a=np.trace(B-np.eye(n))/n;b=(np.trace(B@B.conj().T)/n-1).real
  near(b-2*a.real,np.linalg.norm(B-np.eye(n))**2/n,'three-return-vacuum-scalar-linear-cancellation')
ck(cc['wrong-frozen-Bloch-character-witness']>0,'adverse-twist-control-nonvoid')
print(json.dumps(dict(source='0e4e8c3557146100fab5f6aebb697c64ffdaf234214a50b2f5582fd338a52ca3',status='PASS',checks=dict(cc),total=sum(cc.values()),max_errors=mx),indent=2,sort_keys=True))
