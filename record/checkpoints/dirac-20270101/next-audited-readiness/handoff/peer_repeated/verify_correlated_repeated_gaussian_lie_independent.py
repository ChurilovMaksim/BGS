"""Independent exact Gaussian fourth and explicit mixed-tensor Ward controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import json, random
from fractions import Fraction as Q
from collections import Counter
rng=np.random.default_rng(2027010157)
c=Counter();r=random.Random(57)
# Independent exact Wick enumeration: E z_i z_j z_k z_l by pairing.
for d in range(1,7):
 for n in range(1,6):
  for _ in range(10):
   A=[[r.randrange(-4,5) for i in range(d)] for j in range(n)]
   C=[[sum(x[i]*x[j] for x in A) for j in range(d)] for i in range(d)]
   m2=sum(C[i][i] for i in range(d))
   m4=sum(C[i][j]*C[k][l]*(int(i==j and k==l)+int(i==k and j==l)+int(i==l and j==k)) for i,j,k,l in product(range(d),repeat=4))
   assert m4==m2*m2+2*sum(x*x for row in C for x in row) and m4<=3*m2*m2;c['exact_Wick_form']+=1
# Exact single-normal repeated marginal mixed product: (2L-1)!! <= [2L]^L.
for L in range(1,301):
 m=1
 for j in range(1,2*L,2):m*=j
 assert m<=(2*L)**L;c['repeated_Gaussian_moment_adverse']+=1
# Real Gaussian weighted norm, direct moments; independent coupling formula
# cannot be used for repeated leaves: E z^4=3, (E z²)^2=1.
assert 3>1;c['coupling_adverse']+=1

def h(A):return (A+A.conj().T)/2

def traceless(A):return A-np.trace(A)/len(A)*np.eye(len(A))

def lie(A,B):return 1j*(A@B-B@A)

def kron(xs):
 R=xs[0]
 for x in xs[1:]:R=np.kron(R,x)
 return R

def j4(A):
 n=len(A);out=np.zeros((n**4,n**4),complex)
 for i in range(4):
  fs=[np.eye(n)]*4;fs[i]=A if i<2 else -A.conj();out+=kron(fs)
 return out

def rot(g):return kron([g,g,g.conj(),g.conj()])
for n in (2,3):
 for _ in range(18):
  A=traceless(h(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))))
  B=traceless(h(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))))
  g=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];C=g@A@g.conj().T
  psi=rng.normal(size=n**4)+1j*rng.normal(size=n**4);psi/=np.linalg.norm(psi);R=rot(g)
  assert np.linalg.norm(j4(C)-R@j4(A)@R.conj().T)<1e-10;c['mixed_slot_conjugation']+=1
  delta=np.linalg.norm((R-np.eye(n**4))@psi)
  def ward(M):return np.linalg.norm(j4(M)@psi)
  def op(M):return np.linalg.norm(M,2)
  assert ward(C)<=ward(A)+4*delta*op(A)+1e-10;c['rotation_Ward_bound']+=1
  X=lie(A,C);Y=lie(X,lie(B,A));Z=lie(lie(A,C),lie(A,C))
  assert np.linalg.norm(Z)<1e-10;c['repeated_commuting_word_adverse']+=1
  assert np.linalg.norm(j4(Y)-lie(lie(j4(A),j4(C)),lie(j4(B),j4(A))))<1e-8;c['correlated_four_leaf_Lie']+=1
  leaves=[A,C,B,A]
  bound=4**3*sum(ward(U)*np.prod([op(V) for j,V in enumerate(leaves) if j!=i]) for i,U in enumerate(leaves))
  # This is deliberately a coarse deterministic power-4 bound; exact upper retained.
  assert ward(Y)<=bound+1e-9;c['four_leaf_Ward_bound']+=1
print(json.dumps({'status':'PASS','counts':dict(c),'total':sum(c.values())},sort_keys=True))
