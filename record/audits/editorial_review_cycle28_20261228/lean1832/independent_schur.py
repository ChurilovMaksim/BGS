#!/usr/bin/env python3
"""Exact rational complex matrix checks; no floating-point evidence."""
from fractions import Fraction as F
from random import Random
from itertools import product
R=Random(1832)
Z=(F(0),F(0)); O=(F(1),F(0))
def require(x,msg):
    if not x: raise RuntimeError(msg)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def sub(a,b): return add(a,neg(b))
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a): return a[0],-a[1]
def sq(a): return a[0]**2+a[1]**2
def csum(seq):
    q=Z
    for a in seq:q=add(q,a)
    return q
def eye(n):return [[O if i==j else Z for j in range(n)] for i in range(n)]
def mm(A,B):return [[csum(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def adj(A):return [[conj(a) for a in row] for row in zip(*A)]
def msub(A,B): return [[sub(a,b) for a,b in zip(x,y)] for x,y in zip(A,B)]
def hs(A):return sum(sq(x) for row in A for x in row)
def tr(A):return csum(A[i][i] for i in range(len(A)))
def powers(a,t):
    r=O
    for _ in range(t):r=mul(r,a)
    return r
def plane(n,i,j,a,b):
    q=eye(n)
    q[i][i]=q[j][j]=(a,F(0));q[i][j]=(b,F(0));q[j][i]=(-b,F(0))
    return q
def phase_matrix(n):
    q=eye(n); phases=[O,neg(O),(F(0),F(1)),(F(0),F(-1))]
    for i in range(n):q[i][i]=R.choice(phases)
    return q
checks=0; radius=0; pur=0
for n in range(2,8):
 for _ in range(25):
    U=phase_matrix(n)
    # products of exact rational rotations and complex unit phases
    for _ in range(3):
        i,j=R.sample(range(n),2); k=R.randrange(1,6)
        a,b=F(k*k-1,k*k+1),F(2*k,k*k+1)
        U=mm(U,mm(plane(n,i,j,a,b),phase_matrix(n)))
    require(mm(adj(U),U)==eye(n) and mm(U,adj(U))==eye(n),'unitarity')
    # Include rank zero/full rank; normalized defect excludes zero rank.
    for m in range(n+1):
        J=[[O if i==j and i<m else Z for j in range(n)] for i in range(n)]
        B=mm(mm(U,J),adj(U)); C=mm(mm(J,U),J)
        inside=sum(sq(U[i][j]) for i in range(m) for j in range(m))
        out=sum(sq(U[i][j]) for i in range(m,n) for j in range(m))
        inc=sum(sq(U[i][j]) for i in range(m) for j in range(m,n))
        require(inside==hs(C),'compressed mass')
        require(inside+out==inside+inc==m,'two-sided defect')
        require(hs(msub(B,J))==2*(m-inside),'conjugated projector defect')
        checks+=1
        # general nondiagonal orthogonal projection via independent unitary conjugation
        W=plane(n,0,n-1,F(3,5),F(4,5))
        K=mm(mm(W,J),adj(W)); KB=mm(mm(U,K),adj(U)); KC=mm(mm(K,U),K)
        require(mm(K,K)==K and adj(K)==K,'projection')
        require(hs(msub(KB,K))==2*(tr(K)[0]-hs(KC)),'arbitrary projection identity')
        pur+=1
        for d in [F(0),F(1,100),F(1,8),F(1,2),F(1)]:
            if all(sq(U[i][i]) >= (1-d)**2 for i in range(m)):
                require(max(out,inc)<=2*m*d,'radius defect')
                if m:require(hs(msub(B,J))/m<=4*d,'normalized defect')
                radius+=1
trace=0; tail=0; count=0
for n in range(1,7):
 for _ in range(30):
    # Repeated labels and arbitrary nondiagonal entries; matrix need not be normal.
    labels=[O,neg(O),(F(0),F(1)),(F(3,5),F(4,5)),(F(1,2),F(0)),Z,(F(1,4),F(0)),(F(3,5),F(0))]
    D=[[Z if i>j else R.choice(labels) if i==j else (F(R.randrange(-5,6),3),F(R.randrange(-5,6),4)) for j in range(n)] for i in range(n)]
    W=eye(n)
    if n>=2:W[0][1]=(F(1,3),F(2,3))
    V=[row[:] for row in W]
    if n>=2:V[0][1]=neg(W[0][1])
    A=mm(mm(V,D),W)
    P=eye(n); Q=eye(n)
    for t in range(6):
        z=csum(powers(D[i][i],t) for i in range(n))
        require(tr(P)==z==tr(Q),'triangular and similarity trace identities')
        trace+=1
        for delta in [F(0),F(1,6),F(1,2),F(3,4),F(1)]:
            M=sum(sq(D[i][i]) >= (1-delta)**2 for i in range(n))
            # Exact triangle envelope prior to exp relaxation: use squared comparison.
            bound=M+(n-M)*(1-delta)**t
            require(sq(z)<=bound**2,'annulus trace tail')
            tail+=1
            # Algebraic multiplicity explicitly preserved as repeated labels.
            multiplicities={v:sum(D[i][i]==v for i in range(n)) for v in labels}
            require(M==sum(m for v,m in multiplicities.items() if sq(v)>=(1-delta)**2),'algebraic count')
            count+=1
        P=mm(P,D); Q=mm(Q,A)
# Negative controls: stable projection does not imply the unitary acts as identity;
# an invalid radius assumption may produce leakage too large; Jordan eigenvectors
# do not span although repeated diagonal roots still count twice.
U=[[neg(O), Z],[Z,O]]; J=[[O,Z],[Z,Z]]
require(hs(msub(mm(mm(U,J),adj(U)),J))==0 and hs(msub(mm(U,J),J))==4,'temporal nonidentity guard')
U=plane(2,0,1,F(3,5),F(4,5))
require(sq(U[1][0])>F(1,10) and sq(U[0][0])<(1-F(1,20))**2,'radius premise guard')
Jord=[[O,O],[Z,O]]
require(tr(Jord)==(F(2),F(0)) and hs(msub(Jord,eye(2)))==1,'multiplicity/nonnormal guard')
print(f'PASS {checks} exact split-unitary defect and compressed-mass checks; {pur} arbitrary orthogonal projection identities; {radius} conditional radius inequalities')
print(f'PASS {trace} exact nonnormal triangular/similar trace power checks, {tail} rational finite annulus-tail checks, {count} repeated-label algebraic count checks')
print('PASS three negative controls: temporal defect not UJ-J, radius premise necessary, Jordan algebraic multiplicity not eigenbasis. No native monitor or actual collision pressure tested.')
