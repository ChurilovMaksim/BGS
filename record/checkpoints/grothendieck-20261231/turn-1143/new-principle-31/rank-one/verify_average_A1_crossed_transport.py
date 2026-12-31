import numpy as np
from scipy.linalg import polar
rng=np.random.default_rng(20261231)
def req(v,msg):
    if not v:raise RuntimeError(msg)
def op(A):return np.linalg.norm(A,2)
count=0
for D in (7,11,17):
 for r in (1,3):
  W=polar(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))[0]
  P=W[:,:r]@W[:,:r].conj().T;I=np.eye(D);R=4
  Fs={}
  for a in range(-R,R+1):
   for b in range(-R,R+1):
    q=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D));Fs[a,b]=polar(q)[0]
  leak=lambda F:op((I-P)@F@P)+op((I-P)@F.conj().T@P)
  eta={c:leak(F) for c,F in Fs.items()}
  ks=[(1,0),(0,1),(-1,1),(2,0)]
  inn=list((a,b) for a in range(-R//2,R//2+1) for b in range(-R//2,R//2+1))
  obj=lambda c:eta[c]**2+sum(eta[c[0]+k[0],c[1]+k[1]]**2 for k in ks)
  avg=np.mean([obj(c) for c in inn]);outer=np.mean([e*e for e in eta.values()])
  req(avg<=len(Fs)/len(inn)*(len(ks)+1)*outer+1e-12,'shift counting')
  c=min(inn,key=obj);req(obj(c)<=avg+1e-12,'common center')
  S=polar(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))[0]
  Pp=S.conj().T@P@S
  for k in ks:
    d=(c[0]+k[0],c[1]+k[1]);U=S.conj().T@Fs[d]@Fs[c].conj().T@S
    lhs=op((I-Pp)@U@Pp)+op((I-Pp)@U.conj().T@Pp)
    req(lhs<=eta[c]+eta[d]+1e-10,'product leakage and transport')
    count+=1
print('common translated-window leakage controls PASS',count)
# Low crossed rank marker overlap: choose exact subspace of maximally entangled
# orthogonal supports; verify every vector has max Schmidt squared <=s/n.
checks=0
for n in (9,15,21):
 for r in (1,2,3):
    phases=np.exp(2j*np.pi*np.arange(n)/n)
    V=np.stack([np.diag(phases**i).reshape(-1)/np.sqrt(n) for i in range(r)],axis=1)
    req(op(V.conj().T@V-np.eye(r))<1e-10,'orthogonality')
    for s in (1,2,3):
      A=polar(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0][:,:s]
      B=polar(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0][:,:s]
      c=rng.random(s);c/=np.linalg.norm(c);Y=(A@np.diag(c)@B.conj().T).reshape(-1)
      req(np.linalg.norm(V.conj().T@Y)<=np.sqrt(s*r/n)+1e-10,'low-rank overlap')
      checks+=1
print('low-rank marker overlap controls PASS',checks)
