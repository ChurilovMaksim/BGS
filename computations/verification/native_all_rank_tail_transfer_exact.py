"""Finite exact tail-kernel identities in an orthonormal weighted cylinder basis.
The two rational grades are algebraic checks, not the physical native map.
"""
import sympy as sp
from itertools import product

def require(x):
    if not x: raise AssertionError("tail-transfer identity")
I=sp.eye(2);Z=sp.zeros(2); p=[sp.Rational(9,25),sp.Rational(16,25)]
W=[sp.Rational(3,5)*sp.Matrix([[0,1],[1,0]]),sp.Rational(4,5)*sp.diag(1,-1)]
B=sum((p[i]*W[i] for i in range(2)),Z); gamma=sum(t*t for t in p)
R=3; states=list(product(range(2),repeat=R)); n=len(states)
prob=[sp.prod(p[c] for c in b) for b in states]; root=[sp.sqrt(x) for x in prob]
index={a:i for i,a in enumerate(states)}
def mats(blocks): return sp.BlockMatrix(blocks).as_explicit()
def eq(A,B):return all(v==0 for v in A-B)
Sbl=[[Z.copy() for _ in states] for _ in states]
for i,b in enumerate(states):
    for c in range(2):
        j=index[(c,)+b[:-1]]
        Sbl[i][j]=p[c]*root[i]/root[j]*W[c].H
S=mats(Sbl)
M=[]
for u in range(R+1):
    M.append(mats([[root[i]*root[j]*I if a[:u]==b[:u] else Z for j,b in enumerate(states)] for i,a in enumerate(states)]))
    require(sp.trace(M[-1])==2)
    require(sp.trace(M[-1].H*M[-1])==2*gamma**u)
for u in range(R):
    # Positive covariance is a Gram matrix after conditioning on a common prefix.
    C=M[u+1]-S.H*M[u]*S
    require(C==C.H)
    require(C.is_positive_semidefinite)
print('PASS: prefix trace, HS and conditioned covariance',R+1,R)
def outer(a,k):
    P=I
    for v in a[:k]:P=P*W[v]
    return P
ncheck=0
for d in range(3):
  for u in range(R-d):
    A=M[u]*S**d
    G=mats([[root[i]*root[j]*outer(a,d).H if a[d:d+u]==b[:u] else Z for j,a in enumerate(states)] for i,b in enumerate(states)])
    require(eq(A,G)); ncheck+=1
    # The next prefix test is exactly the unequal predecessor subtraction.
    A=(M[u]-M[u+1])*S**d
    G=mats([[root[i]*root[j]*outer(a,d).H if a[d:d+u]==b[:u] and a[d+u]!=b[u] else Z for j,a in enumerate(states)] for i,b in enumerate(states)])
    require(eq(A,G));ncheck+=1
print('PASS: ordered surplus kernel and predecessor veto',ncheck)
