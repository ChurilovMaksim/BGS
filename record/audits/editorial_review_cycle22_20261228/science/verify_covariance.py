#!/usr/bin/env python3
"""Independent exact finite controls of graph and positive rank mechanism, not the native asymptotic."""
from fractions import Fraction as F
from itertools import product
from random import Random
import argparse, json

def check(ok, msg):
    if not ok: raise ArithmeticError(msg)

def transpose(A): return list(map(list,zip(*A)))
def mul(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in transpose(B)] for row in A]
def add(A,B): return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def sc(c,A): return [[c*a for a in r] for r in A]
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def diag(v): return [[a if i==j else F(0) for j in range(len(v))] for i,a in enumerate(v)]
def trace(A): return sum(A[i][i] for i in range(len(A)))
def outer(v): return [[a*b for b in v] for a in v]
def kron(A,B): return [[A[i][j]*B[k][l] for j in range(len(A)) for l in range(len(B))] for i in range(len(A)) for k in range(len(B))]
def powm(A,m):
    R=eye(len(A))
    for _ in range(m):R=mul(R,A)
    return R
def vec(A,v):return [sum(a*b for a,b in zip(r,v)) for r in A]
def subvec(v,w):return [a-b for a,b in zip(v,w)]
def norm2(v):return sum(a*a for a in v)

def main():
    p=argparse.ArgumentParser();p.add_argument('--wrong-phase',action='store_true');p.add_argument('--wrong-projection',action='store_true');args=p.parse_args()
    rng=Random(181822);counts={}
    # Actual L = [[3,-4],[-2,3]], modular D=2 graph, all free legs exactly recoverable.
    cnt=0
    for q in (2,3,4,5,7,9):
        L=lambda x:((3*x[0]-4*x[1])%q,(-2*x[0]+3*x[1])%q)
        pts=list(product(range(q),repeat=2))
        for a,b,c in product(pts,repeat=3):
            d=tuple((a[i]+b[i]-c[i])%q for i in range(2))
            left=L(d);right=tuple((L(a)[i]+L(b)[i]-L(c)[i])%q for i in range(2))
            check(left==right,'graph equivariance')
            cnt+=1
    counts['signed_graph_equivariance']=cnt
    # Positive covariance cap from a non-orthogonal exact tight frame,
    # distinct dependent factors chosen from a separate rational orthonormal basis.
    V=[(F(1),F(0)),(F(0),F(1)),(F(5,13),F(12,13)),(F(-12,13),F(5,13))]
    W=[(F(3,5),F(4,5)),(F(-4,5),F(3,5)),(F(8,17),F(15,17)),(F(-15,17),F(8,17))]
    pts=[outer(v) for v in V];dep=[outer(w) for w in W]
    for P in pts+dep:check(trace(P)==1 and mul(P,P)==P,'rank one')
    for J in range(6):
        E=sc(0,eye(16));D=sc(0,eye(16))
        for a,b,c in product(range(4),repeat=3):
            A=kron(kron(pts[a],pts[b]),pts[c]);k=rng.randrange(4)
            E=add(E,sc(F(1,64),kron(A,dep[k])))
            D=add(D,sc(F(1,64),kron(A,dep[k^1])))
        check(trace(E)==1,'covariance normalization')
        check(add(E,D)==sc(F(1,8),eye(16)),'PSD cap')
        counts['covariance_mixtures']=J+1
    # Noncommuting rank/trace spectral threshold test with rotated rational PSD covariance.
    R=[[F(3,5),F(-4,5),0],[F(4,5),F(3,5),0],[0,0,1]]
    for _ in range(400):
        weights=[F(rng.randrange(0,101),100) for _ in range(3)]
        C=mul(mul(R,diag(weights)),transpose(R))
        B=diag([F(rng.randrange(0,501),100) for _ in range(3)])
        G=diag([F(B[i][i]<=1) for i in range(3)])
        if args.wrong_projection:G=diag([F(B[i][i]>1) for i in range(3)])
        outside=trace(mul(add(eye(3),sc(-1,G)),C))
        check(outside<=trace(mul(B,C)), 'positive spectral cutoff')
        check(trace(mul(G,C))<=max(weights)*trace(G),'rank bound')
    counts['noncommuting_projector_tests']=400
    # Finite unitary recurrence with projection not commuting with clock.
    Q=mul([[F(3,5),F(-4,5),0],[F(4,5),F(3,5),0],[0,0,1]],
          [[1,0,0],[0,F(5,13),F(-12,13)],[0,F(12,13),F(5,13)]])
    P=diag([1,1,0]); A=mul(mul(P,Q),P)
    check(mul(transpose(Q),Q)==eye(3),'unitary fixture')
    for _ in range(32):
        x=[F(rng.randrange(-7,8),7),F(rng.randrange(-7,8),7),F(0)]
        for m in range(1,13):
            diff=norm2(subvec(vec(powm(A,m),x),vec(powm(Q,m),x)))
            loss=sum(norm2(vec(add(eye(3),sc(-1,P)),vec(powm(Q,j),x))) for j in range(1,m+1))
            check(diff<=m*loss,'Cauchy monitor telescope')
            check(norm2(vec(powm(A,m),x))<=norm2(x),'contraction')
    counts['monitor_telescope_cases']=32*12
    # Exact sine-filter coefficient algebra using arbitrary rational coefficients, z=±1,
    # not numerical validation of the trigonometric eigenvalue.
    for H in range(1,30):
        a=[F(rng.randrange(-20,21),17) for j in range(H)]
        for z in (-1,1):
            b=[a[j]*F(z)**(-j) for j in range(H)]
            actual=[(b[k-1] if k else 0)-z*(b[k] if k<H else 0) for k in range(H+1)]
            predicted=[F(z)**(1-k)*((a[k-1] if k else 0)-(a[k] if k<H else 0)) for k in range(H+1)]
            if args.wrong_phase:predicted=[-x for x in predicted]
            check(actual==predicted,'phase filter coefficients')
    counts['phase_filter_identities']=58
    print(json.dumps({'status':'PASS','checks':counts,'scope':'finite exact controls only; no native asymptotic or full Lean proof'},sort_keys=True))
if __name__=='__main__':main()
