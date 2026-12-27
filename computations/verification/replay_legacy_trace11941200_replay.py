if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product,combinations
from math import comb
import sympy as S
# Noncommuting rational physical matrices, two displacement groups (scalar omitted).
V=[S.Matrix([[1,2,0],[3,1,2],[2,0,1]])/7,S.Matrix([[2,1,3],[1,0,2],[0,3,1]])/8,S.Matrix([[1,0,2],[2,3,0],[1,2,1]])/9,S.Matrix([[0,1,3],[2,0,1],[3,1,2]])/9]
p=[0,0,1]; P=[S.diag(*[int(x==a) for x in p]) for a in range(2)]; W=S.Matrix.hstack(S.eye(3),S.eye(3)); J=[S.Matrix.vstack(*[v*q for q in P]) for v in V]; graphs=[{(0,0),(1,1)},{(0,1),(1,0)},{(0,0),(1,1)},{(0,1),(1,0)}]
B=[]
for j,v in enumerate(V):
    blocks=[[sum((P[c]*v*P[d] for c in range(2) if (a,c) in graphs[j]),S.zeros(3))*(j+1) for a in range(2)] for d in range(2)]
    B.append(S.Matrix.vstack(*(S.Matrix.hstack(*row) for row in blocks)))
L=[W*b for b in B]; M=[j*W+b for j,b in zip(J,B)]
assert all(W*J[i]==V[i] for i in range(4))
for j in range(1,4):
    assert L[j]*J[j-1]==(j+1)*sum((P[c]*V[j]*V[j-1]*P[a] for a,c in graphs[j]),S.zeros(3))
A=[]
for j in range(3):
    A.append(S.Matrix.vstack(S.Matrix.hstack(V[j+1],L[j+1]*J[j],L[j+1]*B[j]),S.Matrix.hstack(S.eye(3),S.zeros(3),S.zeros(3,6)),S.Matrix.hstack(S.zeros(6,3),J[j],B[j])))
H=[S.Matrix.hstack(M[j].T*W.T,W.T,S.eye(6)) for j in range(4)]
for j in range(3): assert H[j]*A[j].T==M[j].T*H[j+1]
for j in range(2):
    G=S.Matrix.vstack(J[j+1].T,J[j].T*B[j+1].T,B[j].T*B[j+1].T)
    assert A[j].T*A[j+1].T==G*H[j+2]
# Exact dynamic memory trace, every date has varying mark.
count=0
for m in range(1,5):
    T=S.eye(6)
    for j in range(m): T=M[j]*T
    val=0
    for seq in product(range(3),repeat=m):
        term=1
        for j in range(m):
            a,d,c=p[seq[(j-1)%m]],p[seq[j]],p[seq[(j+1)%m]]
            term*=V[j][seq[(j+1)%m],seq[j]]*(j+2 if (a,c) in graphs[j] else 1)
        val+=term; count+=1
    assert S.trace(T)==val
print('memory, exact noncommuting augmented identities, dynamic cyclic paths:',count)
# first/last bridges and renewal exact word organization
n=0
for m in range(1,11):
    for mask in product((0,1),repeat=m):
        ix=[i for i,b in enumerate(mask) if b]; key=() if not ix else (ix[0],) if len(ix)==1 else (ix[0],ix[-1]);
        if len(key)==2: assert 0<=len(ix)-2<=key[1]-key[0]-1
        n+=1
    assert 1+m+sum(2**(l-i-1) for i in range(m) for l in range(i+1,m))==2**m
print('first/last defect words',n)
# simultaneous threshold binomial and multiple-lag disjoint interval cover counting
n=0
for m in range(1,55):
    for h in range(1,m+1):
        for k in range(m+1):
            assert sum((-1)**(j-h)*comb(j-1,h-1)*comb(k,j) for j in range(h,k+1))==int(k>=h); n+=1
for m in range(9,30):
    lags=(1,2,4); C=len(lags)*(2*max(lags)+1)
    for r in lags:
        for j in range(m):
            A={ (j+i)%m for i in range(r+1)}
            assert sum(bool(A & {(k+i)%m for i in range(s+1)}) for k in range(m) for s in lags)<=C
print('threshold binomial identities',n)
# Collision reflection sign verified exact on a rational nonsymmetric unitary; root of unity via cyclotomic polynomial.
U=S.Matrix([[0,1,0],[0,0,1],[1,0,0]])*S.Matrix([[F(3,5),F(4,5),0],[-F(4,5),F(3,5),0],[0,0,1]])
z=S.symbols('z'); cyclo=z*z+z+1
D=lambda A:[sum(A[x,(x-s)%3]**2 for x in range(3))/3 for s in range(3)]
for h in range(1,8):
    X=U**h; Y=U**(h+1); d,e=D(X),D(Y); assert sum(d)==1 and sum(e)==1
    assert D(X.T)==[d[(-s)%3] for s in range(3)]
    lhs=sum(sum(X[x,(x-s)%3]*Y[(x-s)%3,x] for x in range(3))**2 for s in range(3))/9
    assert lhs<=sum(d[s]*e[(-s)%3] for s in range(3))
    # exact finite Parseval via Laurent character algebra
    f=[sum(d[s]*z**((-a*s)%3) for s in range(3)) for a in range(3)]
    g=[sum(d[s]*z**((a*s)%3) for s in range(3)) for a in range(3)]
    assert S.rem(S.expand(sum(f[a]*g[a] for a in (1,2))-3*sum((v-S.Rational(1,3))**2 for v in d)),cyclo,z)==0
print('collision reflection/Parseval: 7 exact rational unitaries powers')
# Cone derivative and mixed directional Hessian sign algebra; exact ample margin.
assert F(2,100)+F(1,10000)+F(1,25)<F(61,1000)
assert 1-F(1,10000)-F(1,25)-F(2,5)>F(55,100)
A,B,C,D=S.symbols('A B C D'); H=S.Matrix([[D/B,-1/B],[-1/B,A/B]]); d=S.Matrix([1,1]); assert S.simplify((d.T*H*d)[0]-(A+D-2)/B)==0
print('cone/Hessian exact margins')
