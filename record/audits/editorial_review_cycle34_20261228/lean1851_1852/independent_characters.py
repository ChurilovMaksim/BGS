#!/usr/bin/env python3
"""Independent exact controls: Gaussian-rational matrices and finite characters/positive-form cutoff."""
import itertools as it
from fractions import Fraction as F
def req(v,m):
    if not v: raise RuntimeError(m)
def c(a=0,b=0): return (F(a),F(b))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def cj(x): return (x[0],-x[1])
def norm2(x): return x[0]*x[0]+x[1]*x[1]
def sm(xs): return __import__('functools').reduce(add,xs,c())
def mm(A,B): return [[sm(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def ma(A,B): return [[add(a,b) for a,b in zip(x,y)] for x,y in zip(A,B)]
def ms(A,B): return [[sub(a,b) for a,b in zip(x,y)] for x,y in zip(A,B)]
def adj(A): return [[cj(a) for a in row] for row in zip(*A)]
def eye(n): return [[c(i==j) for j in range(n)] for i in range(n)]
def fsq(A): return sum(norm2(x) for r in A for x in r)
def monom(p,ph): return [[ph[j] if i==p[j] else c() for j in range(len(p))] for i in range(len(p))]
def diag(a): return [[x if i==j else c() for j in range(len(a))] for i,x in enumerate(a)]
counts=0
for h,J,k in it.product(range(1,6),range(1,6),range(1,5)):
    for t in range(h):
        aa=sum(sum(x)%h==t for x in it.product(range(h),repeat=k))
        uu=sum(sum(x)%J!=0 for x in it.product(range(J),repeat=k))
        req(aa==h**(k-1) and uu==J**k-J**(k-1),'fiber')
        req(aa*uu==h**(k-1)*(J**k-J**(k-1)),'count')
        counts+=1
# Exact actual finite complex matrix conjugation and normalized full marginals.
ph=[c(1),c(-1),c(0,1),c(0,-1),c(F(3,5),F(4,5))]
U=[monom(p,x) for p in it.permutations(range(2)) for x in it.product(ph,repeat=2)]
U+= [[[c(F(3,5)),c(F(4,5))],[c(F(-4,5)),c(F(3,5))]]]
matrix=0
for u,a,m in it.product(U[:11],U[::5],U[1::4]):
    req(mm(u,adj(u))==eye(2) and mm(adj(u),u)==eye(2),'unitary')
    x=ms(mm(mm(u,a),adj(u)),mm(mm(m,a),adj(m)))
    d=ms(u,m)
    req(fsq(x)<=4*fsq(d),'telescope')
    req(fsq(mm(a,d))==fsq(d) and fsq(mm(d,a))==fsq(d),'unitary invariance')
    matrix+=1
collision=0
values=[c(),c(1),c(0,1),c(F(2,3),F(-1,5))]
for b,coef in it.product(it.permutations(range(4),2),it.product(values,repeat=2)):
    V=[[coef[i] if j==b[i] else c() for j in range(4)] for i in range(2)]
    req(mm(V,adj(V))==diag([c(norm2(v)) for v in coef]),'row density')
    for d in U[::7]+[[[c(2,1),c(-3,4)],[c(1,2),c(F(1,3),1)]]]:
        req(fsq(mm(d,V))==sum(norm2(coef[j])*sum(norm2(d[i][j]) for i in range(2)) for j in range(2)),'weighted error')
        collision+=1
# Positive-form spectra and rotated orthonormal basis; eigenvalue-at-cutoff must be retained.
cutoffs=0
for vals in it.product(range(6),repeat=3):
    K=[F(v,2) for v in vals]
    # rational orthogonal basis rotated in first 2 coordinates
    R=[[c(F(3,5)),c(F(4,5)),c()],[c(-F(4,5)),c(F(3,5)),c()],[c(),c(),c(1)]]
    G=mm(mm(R,diag([c(k) for k in K])),adj(R))
    req(sum(G[i][i][0] for i in range(3))==sum(K),'trace in rotated basis')
    for u in [F(0),F(1,2),F(1),F(5,4),F(2),F(3)]:
        good=[i for i in range(3) if K[i]<=u]
        req((3-len(good))*u<=sum(K),'spectral Markov')
        for xx in it.product(range(-1,2),repeat=len(good)):
            x=[c(xx[good.index(i)]) if i in good else c() for i in range(3)]
            y=mm(R,[[v] for v in x])
            q=mm(adj(y),mm(G,y))[0][0]
            req(q[1]==0 and q[0]<=u*fsq(y),'simultaneous cutoff')
            cutoffs+=1
# projection residual and injectivity with rational orthogonal rank-one projection.
proj=0
P=diag([c(1),c(0)])
for x in [(F(1),F(1,10)),(F(1),F(1,3)),(F(2),F(-1,4)),(F(1),F())]:
    X=[[c(v)] for v in x]; Y=mm(P,X)
    for Q in U:
        for z in [c(1),c(-1),c(0,1)]:
            for d in [F(1,4),F(1,2),F(3,4)]:
                QX=mm(Q,X); zX=[[mul(z,r[0])] for r in X]
                if fsq(ms(X,Y))>d*d*fsq(X) or fsq(ms(QX,zX))>d*d*fsq(X): continue
                zY=[[mul(z,r[0])] for r in Y]
                req(fsq(Y)>0 and fsq(ms(mm(P,mm(Q,mm(P,Y))),zY))<=(2*d/(1-d))**2*fsq(Y),'projected residual')
                proj+=1
# Exact complex fourth roots supply true discrete character controls.
fourier=0
roots=[c(1),c(0,1),c(-1),c(0,-1)]
for J,h in it.product([1,2,4],repeat=2):
    def chi(u,a,r,i): return mul(roots[(u*r*(4//J))%4],roots[(a*i*(4//h))%4])
    for u,v,a,b in it.product(range(J),range(J),range(h),range(h)):
        req(sm(mul(cj(chi(u,a,r,i)),chi(v,b,r,i)) for r,i in it.product(range(J),range(h)))==c(J*h if u==v and a==b else 0),'Fourier orthogonality')
        for r,i in it.product(range(J),range(h)):
            req(chi(u,a,r,(i-1)%h)==mul(roots[(-a*(4//h))%4],chi(u,a,r,i)),'date shift')
            req(chi(u,a,(r-1)%J,i)==mul(roots[(-u*(4//J))%4],chi(u,a,r,i)),'column shift')
        fourier+=1
# Negative controls catch excluded boundary assumptions and rowwise-to-uniform mistake.
req(sum(v>F(1) for v in [F(1),F(2)])==1 and sum(v>=F(1) for v in [F(1),F(2)])==2,'strict versus inclusive cutoff: equality is retained')
req(fsq(mm([[c(2),c(0)],[c(0),c(1)]],eye(2)))!=fsq(eye(2)),'nonunitary invariance fails')
V=diag([c(1),c(2)])
req(mm(V,adj(V))!=eye(2),'nonunitary matrix not fully flat')
req(F(1,10)**2<1 and 100*F(1,10)**2 == 1 and (100*F(1,10)*F(1,10))**2==1,'small basis errors can sum coherently')
print(f'PASS character fibre/count {counts}; complex conjugation/marginal {matrix}; weighted collision {collision}; positive cutoff {cutoffs}; hard projection {proj}; Fourier {fourier}; four negative controls')
