#!/usr/bin/env python3
"""Finite exact checks for moderate scalar damping, chronological coefficients,
shifted Fourier frames, correlated word graphs, clipped cyclic Hamming witnesses
and the actual obstruction to entrywise absolute cancellation. No numerical proof
of FUP or W6 convergence. The root phases in the finite multiplication tests are
explicit stress-test phases, not the physical W6 coefficients."""
import sys
if sys.flags.optimize or not __debug__:
    raise RuntimeError("Run ordinary Python without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
from math import comb,prod
from random import Random
import json
rng=Random(202612292135)
def ck(ok,m):
    if not ok: raise ArithmeticError(m)
def Z(a,b=0): return (a,b)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def scale(a,s):return (s*a[0],s*a[1])
def con(a):return (a[0],-a[1])
def norm2(a):return a[0]**2+a[1]**2
def sumz(xs):
    a=Z(0)
    for x in xs:a=add(a,x)
    return a
def prodz(xs):
    a=Z(1)
    for x in xs:a=mul(a,x)
    return a
def shift_frame():
    import sympy as sp
    from sympy import cyclotomic_poly
    z=sp.Symbol("z");n=0;zneg=0
    for q in range(2,11):
        mod=sp.Poly(cyclotomic_poly(2*q,z),z);r=2*q
        ks=[0,1]+[0]*(q-2)
        H=[[(2*i*j+ks[j])%r for j in range(q)]for i in range(q)]
        rc=lambda p:sp.rem(sp.Poly(p,z),mod)
        # Exponents are actual unit-circle phases at the primitive 2qth root.
        for i,j in product(range(q),repeat=2):
            col=sum(z**((H[t][j]-H[t][i])%r)for t in range(q))
            ck(rc(col-(q if i==j else 0)).is_zero,"shifted DFT columns orthogonal")
            row=sum(z**((H[j][t]-H[i][t])%r)for t in range(q))
            ck(rc(row-(q if i==j else 0)).is_zero,"shifted DFT rows orthogonal")
            n+=2
        for row in H:
            delta=(row[1]-row[0])%r
            ck(delta%2==1 and min(delta,r-delta)>=1 and not rc(z**delta-1).is_zero,"all rows separate same two columns")
            n+=1
        H0=[[2*i*j%r for j in range(q)]for i in range(q)]
        ck(len(set(H0[0]))==1,"unshifted row genuinely undamped")
        zneg+=1
    return n,zneg
def chron():
    # 2x2 exact Gaussian-rational matrices, noncommuting by construction.
    I=(Z(1),Z(0),Z(0),Z(1)); O=tuple(Z(0) for _ in I)
    def mm(A,B):
        return tuple(add(mul(A[2*i],B[j]),mul(A[2*i+1],B[j+2]))for i,j in product(range(2),repeat=2))
    def plus(A,B):return tuple(add(a,b)for a,b in zip(A,B))
    def times(A,w):return tuple(mul(w,a)for a in A)
    def row(U,fs):return tuple(mul(u,fs[ix//2])for ix,u in enumerate(U))
    zs=[Z(2),Z(-2),Z(0,2),Z(0,-2),Z(Q(6,5),Q(8,5))]
    ct=0;neg=0
    for b in range(2,9):
        for r in range(7):
            A=[]; preds=[];zsamp=zs[r%len(zs)];D=[I]
            for t in range(b):
                f=[Z(Q(3,5),Q(4,5)),Z(Q(1,5),Q(1,5))]
                a=[Q(1,10**8),Q(rng.randrange(2,9),9)] # one exterior, one absorbing state
                U=tuple(Z(rng.randrange(-3,4),rng.randrange(-2,3))for i in range(4))
                p0=[scale(z,1-u) for z,u in zip(f,a)];p1=[scale(z,u)for z,u in zip(f,a)]
                Am=row(U,p0); Ah=row(U,p1); A.append((Am,Ah));preds.append(row(U,f))
                nxt=[O for j in range(len(D)+1)]
                for j,d in enumerate(D):nxt[j]=plus(nxt[j],mm(Am,d));nxt[j+1]=plus(nxt[j+1],mm(Ah,d))
                D=nxt
                for z in zs:
                    ck(norm2(z)==4,"fixed Cauchy radius")
                    g=[mul(s,add(Z(1-u),scale(z,u)))for s,u in zip(f,a)]
                    ck(norm2(g[0])<=(1+Q(1,10**8))**2 and norm2(g[1])<=1,"Cauchy annular admissibility includes exterior leakage")
                ct+=len(zs)
            # sum coefficients = evaluation at 1 ; complex circle forward product.
            C=I;E=I
            for (A0,A1),full in zip(A,preds):
                C=mm(plus(A0,times(A1,zsamp)),C);E=mm(full,E)
            P=O;P1=O;power=Z(1)
            for x in D: P=plus(P,times(x,power));P1=plus(P1,x);power=mul(power,zsamp)
            ck(C==P and E==P1,"exact noncommuting chronology, original operator at z=1");ct+=2
            neg+=int(mm(A[0][0],A[-1][1])!=mm(A[-1][1],A[0][0]))
    ck(neg>20,"negative control noncommutation")
    return ct,neg
def toral_parseval():
    ct=0;reports=[]
    for D,m in ((6,4),(8,4),(10,6)):
        X=list(product(range(D),repeat=2))
        def F(z):a,b=z;return ((3*a-4*b)%D,(-2*a+3*b)%D)
        cycles=[]
        for z in X:
            x=z;s=[]
            for j in range(m):s.append(x);x=F(x)
            ck(x==z,"actual repeated bare clock retained")
            cycles.append(s)
        # Integer amplitudes and weights scaled by D0**m (scales cancel);
        # full root set includes repeated points, coefficients invariant under reroot.
        bs=[];D0=13;A=[];B=[];words=list(product((0,1),repeat=m))
        for s in cycles:
            a,b=min(s);beta=Z(a%5-2,b%7-3);bs.append(beta)
            p=[(3*a+5*b+1)%(D0+1)for a,b in s]
            W=[prod(u if k else D0-u for u,k in zip(p,w))for w in words]
            A.append(W)
        for k,w in enumerate(words):
            B.append(sumz(scale(v,A[j][k])for j,v in enumerate(bs)))
        for r in words:
            row=[]
            for j,s in enumerate(cycles):
                vals=[]
                for (a,b),bit in zip(s,r):
                    p=(3*a+5*b+1)%(D0+1); vals.append(Z(D0-p,(-1)**bit*p))
                row.append(mul(bs[j],prodz(vals)))
            full=sumz(row)
            exact=sumz(mul(B[k],prodz(Z(0,(-1)**bit) if u else Z(1)for bit,u in zip(r,w)))for k,w in enumerate(words))
            ck(exact==full,"every chronological signed row = factored physical root sum")
            if r==words[0]:total=0
            total+=norm2(exact);ct+=1
        l2=sum(norm2(v)for v in B)
        ck(total==2**m*l2 and sumz(B)==scale(sumz(bs),D0**m),"complete Parseval and unmarked amplitude")
        T=[sum(abs(b[0])*A[j][k]for j,b in enumerate(bs))for k in range(len(words))]
        ck(2**m*sum(t*t for t in T)>=sum(T)**2,"raw lower bound independently of root phases")
        for k in (0,1):
            adj=[[min(sum(a!=b for a,b in zip(w,v[s:]+v[:s]))for s in range(m))<=k for v in words]for w in words]
            degree=max(map(sum,adj));ck(degree<=m*sum(comb(m,j)for j in range(k+1)),"cyclic full union degree cap")
            # signed graph: real norm bound and exact complex imaginary cancellation.
            paired=sumz(mul(z,con(y))for i,z in enumerate(B)for j,y in enumerate(B)if adj[i][j])
            ck(paired[1]==0 and abs(paired[0])<=degree*l2,"true full graph not sum of individual alignments");ct+=2
        reports.append([D,m,len(X),len(words)])
    return ct,reports
def clip():
    n=0;yes=no=trans=0
    for m in range(3,8):
        den=257;k=m//4;ws=list(product((0,1),repeat=m))
        ps=lambda seq:[prod(u if b else den-u for b,u in zip(w,seq)) for w in ws]
        edge=[(i,j)for i,x in enumerate(ws) for j,y in enumerate(ws)
              if any(sum(a!=b for a,b in zip(x,y[s:]+y[:s]))<=k for s in range(m))]
        for trial in range(33):
            x=[rng.choice([0,1,-1])for j in range(m)]
            y=([x[(j+1)%m] for j in range(m)] if trial%3==0 else [rng.choice([0,1,-1])for j in range(m)])
            stats=[]
            for s in range(m):
                sl=y[s:]+y[:s]
                ok=sum(a==b and a>=0 for a,b in zip(x,sl))
                bad=sum(a>=0 and b>=0 and a!=b for a,b in zip(x,sl))
                stats.append((ok,bad))
            H=any(ok>=m-k for ok,bad in stats)
            L=all(bad>=k+1 for ok,bad in stats)
            p=lambda s:[1 if i==0 else den-1 if i==1 else 128 for i in s]
            X=ps(p(x));Y=ps(p(y));numer=sum(X[i]*Y[j]for i,j in edge);d=den**(2*m)
            ck(not(H and L) and 0<=numer<=d,"disjoint literal threshold and positive kernel")
            if H:ck((d-numer)*den<=2*m*d,"one forcing alignment");yes+=1
            if L:ck(numer*den<=2*m*d,"all incompatible alignments");no+=1
            if not H and not L:trans+=1
            n+=1
    ck(yes and no and trans,"all true supports exercised")
    return n,yes,no,trans
if __name__=="__main__":
 print(json.dumps(dict(status="PASS",cyclotomic=shift_frame(),chronological=chron(),toral_parseval=toral_parseval(),buffered_graph=clip(),scope="finite frame, coefficient, reroot and positive-clipping identities; no numerical proof of FUP or BGS"),sort_keys=True))
