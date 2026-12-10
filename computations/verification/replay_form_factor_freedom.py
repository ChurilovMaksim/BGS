#!/usr/bin/env python3
"""Exact independent finite checks of algebraic-rank/recovery lemmas.
Optional SymPy performs a low-dimensional scheme-length check; no eigenphase
numerics are used to assert transcendence. Normal and -O modes must agree.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


def require(q,why):
    if not q:raise ArithmeticError(why)


def det(A):
    a=[[F(c) for c in row] for row in A];n=len(a); ans=F(1)
    for i in range(n):
        piv=next((k for k in range(i,n) if a[k][i]),None)
        if piv is None:return F(0)
        if piv!=i:a[i],a[piv]=a[piv],a[i];ans=-ans
        c=a[i][i];ans*=c
        for k in range(i+1,n):
            q=a[k][i]/c
            for j in range(i+1,n):a[k][j]-=q*a[i][j]
    return ans


def rank(A):
    if not A:return 0
    a=[[F(c) for c in row] for row in A];n=len(a); s=0
    for j in range(len(a[0])):
        k=next((k for k in range(s,n) if a[k][j]),None)
        if k is None:continue
        a[s],a[k]=a[k],a[s]
        for k in range(s+1,n):
            q=a[k][j]/a[s][j]
            a[k]=[u-q*v for u,v in zip(a[k],a[s],strict=True)]
        s+=1
        if s==n:break
    return s


def symbolic_checks():
    lj=jr=pf=nr=0
    for r in range(1,5):
        times=range(-4,6)
        for ms in combinations([m for m in times if m],r):
            # One normal common scale c is immaterial for row rank.
            pts=[F(2)**i for i in range(1,r+2)]
            diff=[[m*(pts[i]**m-pts[-1]**m) for i in range(r)] for m in ms]
            full=[[m*pts[i]**m for i in range(r)] for m in ms]
            require(det(diff)!=0 and det(full)!=0,("complex-trace derivative",ms))
            lj+=1
        for ms in combinations(range(1,8),r):
            pts=[F(2)**i for i in range(1,r+1)]
            lim=[[-m*(y**(-m)) for y in pts] for m in ms]
            xs=[F(2)**(-m) for m in ms]
            target=prod(-m*x for m,x in zip(ms,xs,strict=True))*prod(
                    xs[j]-xs[i] for i,j in combinations(range(r),2))
            require(det(lim)==target!=0,("form factor leading Vandermonde",ms))
            R=F(2)**16; nodes=pts+[R]
            D=[]
            for m in ms:
                pos=sum(y**m for y in nodes);neg=sum(y**(-m) for y in nodes)
                D.append([m*(y**m*neg-y**(-m)*pos)/R**m for y in pts])
            require(det(D)!=0,("finite rational form-factor Jacobian",ms))
            jr+=1
    rng=Random(922)
    for n in range(2,12):
        for r in range(1,6):
            for _ in range(7):
                x=[[rng.randrange(-5,6) for i in range(r)] for j in range(n)]
                m=[rng.randrange(1,5) for j in x]
                prefix=[];v=[0]*r; lengths=[];l=0
                for c,z in zip(m,x,strict=True):
                    v=[a+c*b for a,b in zip(v,z,strict=True)];l+=c
                    prefix.append(v);lengths.append(l)
                norm=[[l*c-h*d for c,d in zip(y,v,strict=True)] for h,y in zip(lengths,prefix,strict=True)]
                diffs=[[a-b for a,b in zip(zi,x[0],strict=True)] for zi in x]
                require(rank(prefix)==rank(x) and rank(norm)==rank(diffs),"prefix-rank transfer")
                pf+=1
    # Reduction modulo a nonzero determinant gives distinct Laurent exponents.
    P=101
    for n in range(2,12):
        for xi in (1,10,91,100): # lifts of 1, i, -i, -1 mod 101
            for _ in range(20):
                co={tuple(rng.randrange(7) for i in range(n)):rng.randrange(1,P) for _ in range(14)}
                g={}
                for v,c in co.items():
                    h=min(v);u=tuple(j-h for j in v)
                    g[u]=(g.get(u,0)+c*pow(xi,h,P))%P
                require(len({tuple(z-v[-1] for z in v[:-1]) for v in g})==len(g),"distinct normal form")
                pts=[rng.randrange(1,P) for i in range(n-1)];pts.append(xi*pow(prod(pts),-1,P)%P)
                def ev(f):return sum(c*prod(pow(y,h,P) for y,h in zip(pts,v,strict=True)) for v,c in f.items())%P
                require(ev(g)==ev(co),"determinant specialization")
                nr+=1
    return lj,jr,pf,nr


def recovery_checks():
    mixed=silent=small=0
    for n in range(2,107):
        a,b=n//2,(n+1)//2;G=a*b
        require(set((b*i-j)%G for i in range(a) for j in range(b))==set(range(G)),"mixed-radix sharpness")
        require(all(i*(n-i)<=G for i in range(n+1)),"extreme supports")
        mixed+=1
    rng=Random(1957)
    for p in (3,5,7,11,13,17,19):
        for n in range(2,p+1):
            G=n*n//4
            for _ in range(9):
                a=rng.randrange(1,n);b=rng.randrange(1,n-a+1)
                A=[rng.randrange(1,p) for i in range(a)];B=[rng.randrange(1,p) for j in range(b)]
                w=Counter(x*y%p for x in A for y in B)
                j0=rng.randrange(1,15);d=len(w)
                # Residue cancellation is allowed; not every coefficient disappears.
                require(sum(w.values())%p!=0 and d<=G,"characteristic bound")
                require(any(sum(c*pow(z,j,p) for z,c in w.items())%p for j in range(j0,j0+d)),
                        "a nonzero grouped weight cannot vanish on a d-block")
                silent+=1
        n=p+2
        for t in range(1,p):
            for m in range(1,15):
                nodes=[t]*p+[1]*(n-p)
                v=sum(pow(y,m,p) for y in nodes)*sum(pow(y,-m,p) for y in nodes)%p
                require(v==(n-p)**2%p,"invisible p-block");small+=1
    def ds(A):return Counter((i-j)%12 for i in A for j in A)
    A=(0,1,4,6);B=(0,1,3,7)
    require(ds(A)==ds(B)==Counter({k:4 if k==0 else 2 if k==6 else 1 for k in range(12)}),"homometry")
    gaps=lambda a:sorted((a[(j+1)%len(a)]-x)%12 for j,x in enumerate(a))
    require(gaps(A)!=gaps(B),"not dihedral equivalent")
    for p in (7,11,13):
        for t in range(1,p):
            for m in range(1,22,2):
                zs=[1,t,-t]
                v=sum(pow(y,m,p) for y in zs)*sum(pow(y,-m,p) for y in zs)%p
                require(v==1,"odd sampling ambiguity")
    return mixed,silent,small


def bezout_checks():
    # N=3, fixed determinant ξ. Work in the quotient by permutation;
    # the labelled symmetric-coordinate map has degree 3!=6.
    import sympy as sp
    A,B=sp.symbols('A B');cases=0
    for xi in (1,-1):
        ps=[sp.Integer(3),A, A**2-2*B]
        for m in range(3,8):
            ps.append(sp.expand(A*ps[-1]-B*ps[-2]+xi*ps[-3]))
        for M in range(1,6):
            for q,v in [(0,0),(2,-3)]:
                gb=sp.groebner([ps[M]-q,ps[M+1]-v],A,B,order='grlex')
                lead=[g.LM(order=gb.order).exponents for g in gb.polys]
                bound=M*(M+1)+2
                mons=[(i,j) for i in range(bound) for j in range(bound)
                      if not any(i>=a and j>=b for a,b in lead)]
                require(all(max(i,j)<bound-1 for i,j in mons),"truncated staircase")
                require(6*len(mons)==3*M*(M+1),("scheme length",xi,M,q,v,lead))
                cases+=1
    return cases


if __name__=="__main__":
    print("rational complex Jacobians, form-factor Jacobians, prefix ranks, determinant reductions:",symbolic_checks())
    print("complete mixed-radix tables, nonvanishing blocks, small-characteristic controls:",recovery_checks())
    print("independent exact N=3 Groebner/Bezout fibers:",bezout_checks())
