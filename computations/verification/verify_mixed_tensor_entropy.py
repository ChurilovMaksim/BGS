"""Finite conditional mechanisms of mixed collective entropy, CP Thm. 5/Lemma 6."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__:raise SystemExit('ERROR: optimization disables this verification')
import numpy as np,itertools as it,math,random,json
from fractions import Fraction as F
rng=random.Random(67);nr=np.random.default_rng(20261230);C={}
def add(k):C[k]=C.get(k,0)+1
# Exact overlap cap and excess loss, including highly skewed same-marginal joint tables.
for n in (2,3,7,41):
  for m in range(2,13):
    for rep in range(7):
      B=[[0 for i in range(m)] for j in range(m)]
      for j in range(rng.randrange(1,10)):
        ix=rng.sample(range(m),rng.randrange(1,m+1));w=rng.randrange(1,23)
        for a,b in zip(ix,ix[1:]+ix[:1]):B[a][b]+=w
      D=sum(map(sum,B));r=[F(sum(z),D) for z in B]
      eta=sum(max(F(0),x-F(1,n)) for x in r);actual=F(0);capped=F(0)
      for j,q in enumerate(r):
        if not q:continue
        M=max(F(B[i][j],D)/q for i in range(m))
        actual+=q*(1-M);capped+=q*(1-min(F(1),n*q*M))
      assert capped>=actual-2*eta;add('exact_capped_transport_tables')
def haar(n):
  X=nr.normal(size=(n,n))+1j*nr.normal(size=(n,n));Q,R=np.linalg.qr(X);return Q*np.exp(-1j*np.angle(np.diag(R)))
def pov(n,m,kind):
  h=1 if kind=='rank1' else n
  V=np.linalg.qr(nr.normal(size=(m*h,n))+1j*nr.normal(size=(m*h,n)))[0]
  return [z.conj().T@z for z in np.array_split(V,m)]
def sq(A):
  v,S=np.linalg.eigh((A+A.conj().T)/2);return (S*np.sqrt(np.maximum(v,0)))@S.conj().T
def ent(p):
  x=np.array(p);x=x[x>1e-14];return -float(x@np.log(x))
def tensor(E,F):return [np.kron(e,f) for e in E for f in F]
for n in (2,3):
  for pr in (0,1,2):
    for trial in range(3):
      t=2;E=pov(n,n+2,'rank1' if pr!=0 else 'mixed')
      if pr==2:
        # Force heavy and small mixed priors on purpose.
        E=[.43*np.eye(n)]+[.57*z for z in E]
      E2=pov(n,n+1,'mixed')
      B=haar(n);X1=[[z for z in v] for v in [E,E2]];Z1=[[B@z@B.conj().T for z in v] for v in [E,E2]]
      X=tensor(*X1);Z=tensor(*Z1);d=n*n;C0=[]
      for A,F0 in zip(X1,Z1):
        m=[np.trace(z).real/n for z in F0];dm=sum(max(0,q-1/n) for q in m);vr=[];gr=[];mr=[]
        for j,z in enumerate(F0):
          c=max(np.linalg.norm(sq(a)@sq(z),2)**2 for a in A)
          h=np.linalg.norm(sum(a@z@a for a in A),2)
          g=max(np.trace(a@z).real for a in A)/(n*m[j])
          assert h<=c+3e-10 and c<=min(1,n*m[j]*g)+3e-10;vr.append(c);mr.append(g)
        e=sum(q*(1-g) for q,g in zip(m,mr));k0=sum(-q*math.log(v) for q,v in zip(m,vr))
        assert k0>=e-2*dm-1e-9 and k0>=ent(m)-math.log(n)+e-1e-9;C0.append(vr);add('local_CP_row_checks')
      full=[max(np.linalg.norm(sq(a)@sq(z),2)**2 for a in X) for z in Z]
      target=np.ravel(np.outer(*C0));assert np.max(abs(full-target))<3e-10
      Fjoint=pov(d,d+1,'mixed')
      for f in Fjoint:
        rho=f/np.trace(f).real;p=[np.trace(rho@v).real for v in X];q=[np.trace(rho@v).real for v in Z]
        assert ent(p)+ent(q)>=-np.dot(q,np.log(full))-1e-9;add('mixed_collective_entropy_states')
      add('global_soft_tensor_products')
# Splitting a projective label into redundant outcomes raises its genuine conditional
# entropy even when the frame vectors repeat; no orthonormal-basis identity is used.
for k in (2,3,7,100):
  assert abs(ent(np.repeat(1/k,k))-math.log(k))<1e-12;add('duplicate_labels')
print(json.dumps({'status':'PASS','coverage':C,'boundary':'finite checks; no proof of quantum entropy theorem by numerics'},sort_keys=True))
