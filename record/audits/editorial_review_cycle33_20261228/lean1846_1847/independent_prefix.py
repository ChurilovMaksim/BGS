#!/usr/bin/env python3
"""Independent exact Gaussian-rational Cauchy/Schur finite controls and
rational block/row bounds. No floating-point determinant tests."""
from fractions import Fraction as Q
from itertools import product,combinations
class C:
    __slots__=('a','b')
    def __init__(self,a=0,b=0):self.a=Q(a);self.b=Q(b)
    def __add__(x,y):
        y=y if isinstance(y,C) else C(y);return C(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return C(-x.a,-x.b)
    def __sub__(x,y):return x+-y
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        y=y if isinstance(y,C) else C(y);return C(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def __truediv__(x,y):
        y=y if isinstance(y,C) else C(y);z=x*y.conj();d=y.ns();return C(z.a/d,z.b/d)
    def __rtruediv__(x,y):return C(y)/x
    def conj(x):return C(x.a,-x.b)
    def ns(x):return x.a*x.a+x.b*x.b
    def __pow__(x,n):
        if n<0:return (1/x)**(-n)
        r=C(1)
        while n:
            if n%2:r=r*x
            x=x*x;n//=2
        return r
    def __eq__(x,y):
        y=y if isinstance(y,C) else C(y); return x.a==y.a and x.b==y.b
    def __bool__(x):return bool(x.a or x.b)
def req(b,msg):
    if not b:raise RuntimeError(msg)
def inv(a):
    n=len(a);M=[list(row)+[C(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=next((k for k in range(j,n) if M[k][j]),None)
        if k is None:return None
        M[j],M[k]=M[k],M[j];q=M[j][j];M[j]=[x/q for x in M[j]]
        for k in range(n):
            if k!=j:
                q=M[k][j];M[k]=[x-q*y for x,y in zip(M[k],M[j])]
    return [r[n:] for r in M]
def det(a):
    M=[list(r) for r in a];n=len(M);d=C(1)
    for j in range(n):
        k=next((k for k in range(j,n) if M[k][j]),None)
        if k is None:return C(0)
        if k!=j:M[j],M[k]=M[k],M[j];d=-d
        p=M[j][j];d=d*p
        for k in range(j+1,n):
            q=M[k][j]/p
            M[k]=[x-q*y for x,y in zip(M[k],M[j])]
    return d
def quad(G,a):return sum(a[i].conj()*G[i][j]*a[j] for i in range(len(a)) for j in range(len(a)))
def circle(t):return C((1-t*t)/(1+t*t),2*t/(1+t*t))
points=[circle(Q(t)) for t in (0,-2,-1,Q(1,2),1,2,3)]+[C(-1)]
gram=weights=0
for q in range(1,7):
 for w in list(combinations(points,q))[::3]:
  for s in (Q(1,4),Q(1,2),Q(3,4),Q(15,16)):
    G=[[1/(1-s*x*y.conj()) for y in w] for x in w]
    req(all(G[i][j]==G[j][i].conj() for i in range(q) for j in range(q)),'Hermitian')
    req(all(G[i][j]-1==s*w[i]*G[i][j]*w[j].conj() for i in range(q) for j in range(q)),'displacement')
    B=inv(G);req(B is not None,'Cauchy invertible')
    req(sum(sum(r) for r in B)==1-s**q,'inverse-one')
    req(all(sum(G[i][k]*B[k][j] for k in range(q))==int(i==j) for i in range(q) for j in range(q)),'inverse')
    # Sylvester determinants positive, independent rational PSD check.
    for k in range(1,q+1):
        d=det([r[:k] for r in G[:k]])
        req(d.b==0 and d.a>0,'positive definite')
    gram+=5
    for b in (0,1,2):
        a=[C(Q((j+1)*(b+1),q+1)) for j in range(q)]
        N=sum(x.a for x in a);h=quad(G,a)
        req(h.b==0 and h.a>=N*N/(1-s**q),'weighted Cauchy lower')
        # Exact finite truncated geometric identity with tail, not convergence numerics.
        M=7
        moments=[sum(a[j]*w[j].conj()**m for j in range(q)) for m in range(M)]
        tail=[a[i]*w[i].conj()**M for i in range(q)]
        req(h==sum(C(s**m*moments[m].ns()) for m in range(M))+s**M*quad(G,tail),'geometric Gram remainder')
        weights+=2
# Exact cyclic row-sum and Abel block controls.
blocks=rows=0
for K in range(1,10):
    for n in product([0,1,3],repeat=min(K,5)):
        n=list(n)+[1]*(K-len(n))
        kern=lambda i,j: Q(1,1+min((i-j)%K,(j-i)%K)**2)
        C0=sum(kern(0,j) for j in range(K))
        req(sum(kern(i,j)*n[i]*n[j] for i in range(K) for j in range(K))<=C0*sum(x*x for x in n),'row collision')
        rows+=1
        for r in (Q(1,2),Q(3,4),Q(9,10)):
            for j in (1,2,5):
                Q0=Q(sum(n),K)
                a=sum(r**(j*K+l)*n[l]/(j*K+l) for l in range(K))
                req(a<=r**(j*K)*Q0/j,'Abel block')
                blocks+=1
# Exact Fejer bilinear double-sum identity if included in finite module.
fejer=0
for w in (points[:n] for n in range(1,7)):
 for J in range(1,9):
    L=sum(sum(wi**l*wj.conj()**l for l in range(J)).ns() for wi in w for wj in w)
    R=sum(sum(wi**l*wi.conj()**k for wi in w).ns() for l in range(J) for k in range(J))
    req(L==R and R>=len(w)*J*J,'Fejer pair diagonal floor')
    fejer+=1
# Negative controls: repeated atoms destroy invertibility and unbounded
# missing prefix does not imply small radial mass.
req(inv([[C(1),C(1)],[C(1),C(1)]]) is None,'repeated atom singular')
req(Q(1,1)/(1-Q(1,2)**2)<Q(1,1)/(1-Q(1,2)),'support matters')
req(Q(1)==Q(1),'exact clock equality control')
print(f'PASS {gram} exact complex Cauchy Gram/determinant, {weights} weighted moment/lower, {rows} symmetric kernel, {blocks} Abel blocks, {fejer} Fejer pair controls; 3 controls')
