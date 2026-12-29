#!/usr/bin/env python3
"""Independent Gaussian-rational controls for guarded mixed words and all-lag observation."""
from fractions import Fraction as F
import itertools as it
import functools as ft
def req(v,m):
    if not v: raise RuntimeError(m)
def c(a=0,b=0): return (F(a),F(b))
def plus(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return plus(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a): return (a[0],-a[1])
def norm2(a): return a[0]*a[0]+a[1]*a[1]
def sm(xs): return ft.reduce(plus,xs,c())
def mm(A,B): return [[sm(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def ma(A,B): return [[plus(a,b) for a,b in zip(x,y)] for x,y in zip(A,B)]
def ms(A,B): return [[sub(a,b) for a,b in zip(x,y)] for x,y in zip(A,B)]
def adj(A): return [[cj(a) for a in row] for row in zip(*A)]
def scale(A,t): return [[mul(c(t),a) for a in row] for row in A]
def eye(n): return [[c(i==j) for j in range(n)] for i in range(n)]
def zero(n,m): return [[c() for j in range(m)] for i in range(n)]
def diag(a): return [[x if i==j else c() for j in range(len(a))] for i,x in enumerate(a)]
def frob2(A): return sum(norm2(x) for r in A for x in r)
def powers(A,n):
    out=[eye(len(A))]
    for j in range(n): out.append(mm(A,out[-1]))
    return out
def block_put(A,B,i,j):
    n,m=len(B),len(B[0])
    for a,b in it.product(range(n),range(m)): A[i*n+a][j*m+b]=B[a][b]
def col(v): return [[x] for x in v]
def mat_sum(xs,n,m): return ft.reduce(ma,xs,zero(n,m))
def inner(A,B): return mm(adj(A),B)[0][0]
phases=[c(1),c(-1),c(0,1),c(0,-1),c(F(3,5),F(4,5))]
def shift(d,q,phase):
    S=zero(d,d)
    for i in range(d-1):S[i+1][i]=mul(c(q),phase)
    return S
def basis(d,i):return col([c(i==j) for j in range(d)])
def ev(D,word,x):
    for b in reversed(word):x=mm(D if b else adj(D),x)
    return x
def poscoef(Y,s):
    if s>=len(Y):return c()
    return sm(inner(Y[j],Y[j+s]) for j in range(len(Y)-s))
words=equal=roundtrip=observation=nonnegative=late=near=0
for p,q,phase in it.product(range(1,5),[F(3,5),F(4,5),F(1)],phases):
    d=2*p+3;D=shift(d,q,phase);x=basis(d,1)
    Y={-p:x}
    for t in range(-p,p):Y[t+1]=mm(D,Y[t])
    e=1-q*q
    for t in range(-p,p):
        gap=ms(Y[t],mm(adj(D),mm(D,Y[t])))
        req(frob2(gap)<=frob2(Y[t])-frob2(mm(D,Y[t])),'roundtrip squared defect')
        req(frob2(ms(mm(adj(D),Y[t+1]),Y[t]))<=e*e,'backward step bound')
        roundtrip+=1
    groups={}
    for l in range(p+1):
        for word in it.product([False,True],repeat=l):
            t=sum(1 if b else -1 for b in word)
            actual=ev(D,word,Y[0])
            req(frob2(ms(actual,Y[t]))<=(l*e)**2,'actual guarded word tracking')
            w={F(3,5):F(4,5),F(4,5):F(3,5),F(1):F(0)}[q]
            req(frob2(actual)==q**(2*(p+l)),'guarded raw word norm')
            req(abs(q**(p+l)-q**p)<=p*w+(1-q**p),'guarded near norm')
            near+=1
            for other in groups.setdefault(t,[]):
                req(frob2(ms(actual,other))<=(2*p*e)**2,'equal displacement whole words')
                equal+=1
            groups[t].append(actual)
            words+=1
# Exact scalar histories of actual weighted nilpotent contractions. The
# observation coefficient is normalized by its actual defect energy.
for d,q,phase in it.product(range(2,7),[F(0),F(3,5),F(4,5),F(1)],phases):
    D=shift(d,q,phase)
    w={F(0):F(1),F(3,5):F(4,5),F(4,5):F(3,5),F(1):F(0)}[q]
    K=diag([c(w)]*(d-1)+[c(1)])
    req(mm(adj(K),K)==ms(eye(d),mm(adj(D),D)),'actual defect operator')
    for x in [basis(d,0),basis(d,d-1),col([c(F(3,5)),c(0,F(4,5))]+[c()]*(d-2))]:
        X=[x]
        for j in range(2*d+5):X.append(mm(D,X[-1]))
        Y=[mm(K,z) for z in X]
        for n in range(1,d+2):
            B=sum(frob2(z) for z in Y[:n]);terminal=frob2(X[n])
            req(B==1-terminal,'exact observation energy')
            eps=q**n if n<d else F(0)
            req(terminal<=eps*eps,'terminal norm upper')
            for s in range(1,d+3):
                actual=inner(x,X[s])
                tot=sm(inner(Y[j],Y[j+s]) for j in range(n))
                req(actual==plus(tot,inner(X[n],X[n+s])),'exact offset observation telescoping')
                if eps<1:
                    req(B>0,'nonzero normalization mass')
                    qcoef=mul(c(1/B),poscoef(Y[:n],s))
                    req(norm2(sub(actual,qcoef))<=(eps+2*eps*eps)**2,'all-lag normalized observation bound')
                if s>=n:
                    req(norm2(actual)<=eps*eps,'late raw moment bound')
                    late+=1
                observation+=1
            if B:
                for z in [c(1),c(-1),c(0,1),c(0,-1)]:
                    power=c(1);v=zero(d,1)
                    for y in Y[:n]:
                        v=ma(v,[[mul(power,r[0])] for r in y]);power=mul(power,z)
                    req(frob2(v)/B>=0,'positive normalized polynomial')
                    powers_z=[c(1)]
                    for _ in range(n-1):powers_z.append(mul(powers_z[-1],z))
                    expanded=sm(mul(mul(cj(powers_z[i]),powers_z[j]),inner(Y[i],Y[j])) for i,j in it.product(range(n),repeat=2))
                    req(expanded==c(frob2(v)),'actual polynomial double-sum expansion')
                    nonnegative+=1
# Negative controls demonstrate distinct native concepts.
D=shift(3,F(1),c(1)); x=basis(3,0)
req(frob2(ms(mm(adj(D),x),x))==1,'unguarded predecessor cannot be assumed')
req(inner(x,mm(D,x))==c() and inner(x,mm(adj(D),mm(D,x)))==c(1),'mixed product not signed moment product')
req(poscoef([basis(2,0),basis(2,1)],2)==c(),'finite polynomial cannot keep high lags')
print(f'PASS roundtrip {roundtrip}; actual words {words}; near norms {near}; equal-displacement pairs {equal}; all-lag observation {observation}; late moments {late}; positive polynomial/expansion {nonnegative}; three negative controls')
