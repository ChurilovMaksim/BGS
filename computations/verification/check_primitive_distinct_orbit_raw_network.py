#!/usr/bin/env python3
"""Exact Gaussian-integer and actual toral finite controls for primitive orbit fusion.
These are finite algebra/arithmetic replays, not an analytic W6 proof or numerical fit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, deque
from itertools import product
from math import factorial, lcm, prod
import random

I = (1, 0, 0, 1)
L = (3, -4, -2, 3)
Li = (3, 4, 2, 3)
Z = (0, 0)


def mm(a,b):
    p,q,r,s=a; x,y,z,w=b
    return (p*x+q*z,p*y+q*w,r*x+s*z,r*y+s*w)


def mp(d):
    out=I
    for _ in range(abs(d)):
        out=mm(out,L if d>=0 else Li)
    return out


def det(a):
    x,y,z,w=a
    return x*w-y*z


def matadd(a,A,b,B):
    return tuple(a*x+b*y for x,y in zip(A,B))


def mv(A,x,D):
    a,b,c,d=A; p,q=x
    return ((a*p+b*q)%D,(c*p+d*q)%D)


def add(x,y,D):
    return ((x[0]+y[0])%D,(x[1]+y[1])%D)


def scale(a,x,D):
    return (a*x[0]%D,a*x[1]%D)


def gadd(x,y):
    return (x[0]+y[0],x[1]+y[1])


def gmul(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])


def gsum(xs):
    ans=Z
    for x in xs: ans=gadd(ans,x)
    return ans


def gprod(xs):
    ans=(1,0)
    for x in xs: ans=gmul(ans,x)
    return ans


def norm(x):
    return x[0]*x[0]+x[1]*x[1]


def roots(m):
    A=matadd(1,mp(m),-1,I); D=abs(det(A))
    a,b,c,d=A
    gens=((d%D,-c%D),(-b%D,a%D))
    # Images of adj(A) in (Z/D)^2 generate the true toral kernel.
    todo=deque([Z]); seen={Z}
    while todo:
        x=todo.popleft()
        for g in gens:
            y=add(x,g,D)
            if y not in seen: seen.add(y);todo.append(y)
    assert len(seen)==D and all(mv(A,x,D)==Z for x in seen)
    return D,tuple(sorted(seen))


def orbit(x,m,D):
    return tuple(mv(mp(t),x,D) for t in range(m))


def shortest_lag_fibres():
    tests=points=negative_lags=0
    for m in range(1,7):
        D,G=roots(m);points+=D
        coeffs=list(product(range(-2,3),repeat=2)) if m<6 else [(1,-1),(1,1),(0,2),(-2,1)]
        for t in range(m):
            d=t if 2*t<=m else t-m
            negative_lags+=int(d<0)
            assert abs(2*d)<=m and all(mv(mp(t),x,D)==mv(mp(d),x,D) for x in G)
            tr=mp(d)[0]+mp(d)[3]
            for a,b in coeffs:
                if a==b==0 or (d==0 and a+b==0):continue
                A=matadd(a,I,b,mp(d));q=abs(det(A))
                assert det(A)==a*a+b*b+a*b*tr and q>0
                assert q<=(abs(a)+abs(b))**2*(mp(m//2)[0]+mp(m//2)[3])
                hist=Counter(mv(A,x,D) for x in G)
                assert len(set(hist.values()))==1
                assert max(hist.values())<=q
                tests+=1
    print(f"Shortest lag: {points} actual toral roots, {tests} exact integer determinant/fibre bounds, {negative_lags} genuinely negative lag reps.")


def parseval():
    rng=random.Random(1899); count=0; collision=0; noninjective=0
    D=4; G=tuple(product(range(D),repeat=2))
    rootchar=((1,0),(0,1),(-1,0),(0,-1))
    for r in (1,2):
        for m in range(1,7):
            K=[x for x in G if mv(mp(m),x,D)==x]
            for t in range(m):
                for trial in range(3):
                    # Product of complex amplitudes along the actual L-shift.
                    f={x:(rng.randrange(-2,3),rng.randrange(-2,3)) for x in K}
                    h={x:(rng.randrange(-2,3),rng.randrange(-2,3)) for x in K}
                    g={x:gmul(f[x],h[mv(mp(t),x,D)]) for x in K}
                    A=[matadd(rng.randrange(-2,3),I,rng.randrange(-2,3),mp(t)) for _ in range(r)]
                    Fx=lambda x:tuple(mv(a,x,D) for a in A)
                    groups={}
                    for x in K:groups.setdefault(Fx(x),[]).append(g[x])
                    push_energy=sum(norm(gsum(xs)) for xs in groups.values())
                    kernel=max(map(len,groups.values()))
                    assert all(len(xs)==kernel for xs in groups.values())
                    assert push_energy<=kernel*sum(norm(z) for z in g.values())
                    total=0
                    for gam in product(G,repeat=r):
                        def phase(x):
                            ex=sum(sum(a*b for a,b in zip(u,v)) for u,v in zip(gam,Fx(x)))
                            return rootchar[(-ex)%4]
                        total+=norm(gsum(gmul(y,phase(x)) for x,y in g.items()))
                    assert total==len(G)**r*push_energy
                    count+=1; noninjective+=int(kernel>1);collision+=int(len(groups)==1)
    assert noninjective and collision
    print(f"Pushforward: {count} exact complex Fourier/fibre Parseval equalities and Cauchy bounds ({noninjective} noninjective, {collision} collapsed maps).")


def partitions(n):
    if n==0:
        yield ()
    else:
        for pp in partitions(n-1):
            yield pp+((n-1,),)
            for j in range(len(pp)):
                yield pp[:j]+(pp[j]+(n-1,),)+pp[j+1:]


def mu(pp):
    return prod((-1)**(len(B)-1)*factorial(len(B)-1) for B in pp)


def exact_mobius():
    rng=random.Random(10001899); nparts=patterns=tuples=0;positive=0
    rs={m:roots(m) for m in (1,2,3)}
    for s in (2,3,4,5):
        for trial in range(10):
            r=1+s%2
            ms=[rng.randrange(1,4) for _ in range(s)] if trial%3 else [2]*s
            D=lcm(*(rs[m][0] for m in ms))
            P=[]; fs=[]; oid={}
            for m in set(ms):
                q,R=rs[m]
                Pm=[]
                for x in R:
                    o=orbit(x,m,q)
                    if len(set(o))!=m:continue
                    xx=scale(D//q,x,D)
                    Pm.append(xx)
                    oid[xx]=(m,min(orbit(xx,m,D)))
                P.append((m,Pm))
            prim=dict(P)
            for m in ms:
                # Include one complete orbit and extra roots; signed amplitudes
                # need not be invariant under rerooting for this exact control.
                a=rng.choice(prim[m]);A=set(orbit(a,m,D))
                A|=set(rng.sample(prim[m],min(3,len(prim[m]))))
                fs.append({x:(rng.choice((-2,-1,1,2)),rng.randrange(-2,3)) for x in A})
            C=[tuple(rng.choice((-2,-1,1,2)) for _ in range(r)) for _ in range(s)]
            if trial%3==0: C[1]=tuple(-v for v in C[0])
            def rowval(xs):
                return tuple((sum(C[v][j]*xs[v][0] for v in range(s))%D,
                              sum(C[v][j]*xs[v][1] for v in range(s))%D) for j in range(r))
            etas=[rowval(tuple(rng.choice(tuple(f)) for f in fs)),tuple(Z for _ in range(r))]
            for eta in etas:
                data=[]
                for xs in product(*(tuple(f) for f in fs)):
                    if rowval(xs)==eta:
                        data.append((xs,gprod(fs[v][x] for v,x in enumerate(xs))))
                tuples+=len(data)
                wanted=gsum(w for xs,w in data if len({oid[x] for x in xs})==s)
                vals=[]
                for pp in partitions(s):
                    direct=gsum(w for xs,w in data if all(len({oid[xs[v]] for v in B})==1 for B in pp))
                    fused=Z
                    if all(len({ms[v] for v in B})==1 for B in pp):
                        # Enumerate independently selected anchor and shift for
                        # each block, with no distinct-between-block assumption.
                        blocks=[]
                        for B in pp:
                            m=ms[B[0]]; opts=[]
                            for x in fs[B[0]]:
                                oo=orbit(x,m,D)
                                assert len(set(oo))==m
                                for ts in product(range(m),repeat=len(B)-1):
                                    ys=(x,)+tuple(oo[t] for t in ts)
                                    if not all(y in fs[v] for v,y in zip(B,ys)):continue
                                    opts.append((dict(zip(B,ys)),gprod(fs[v][y] for v,y in zip(B,ys))))
                            blocks.append(opts)
                        terms=[]
                        for assignments in product(*blocks):
                            row={v:x for a,_ in assignments for v,x in a.items()}
                            if rowval(tuple(row[v] for v in range(s)))==eta:
                                terms.append(gprod(w for _,w in assignments))
                        fused=gsum(terms)
                    assert fused==direct
                    positive+=int(fused!=Z and len(pp)<s)
                    vals.append(gmul((mu(pp),0),fused)); nparts+=1
                assert gsum(vals)==wanted
                patterns+=1
    assert positive
    print(f"Möbius/reroot: {patterns} complex affine scores, {nparts} exact partition expansions, {tuples} contributing tuples, {positive} nonzero true coincidence sectors.")


def partial_basis():
    rng=random.Random(189901);marginals=powers=0
    G=tuple(product(range(4),repeat=2))
    for r in range(1,4):
        for trial in range(5):
            # Upper triangular integer matrices, diagonal ±1, hence unimodular.
            A=[[(((-1)**rng.randrange(2)) if i==j else rng.randrange(-2,3) if i<j else 0)
                for j in range(r)] for i in range(r)]
            B=[[(((-1)**rng.randrange(2)) if i==j else rng.randrange(-2,3) if i>j else 0)
                for j in range(r)] for i in range(r)]
            for T in (A,B):
                for ix in product((False,True),repeat=r):
                    def proj(gamma):
                        return tuple((sum(T[i][j]*gamma[i][0] for i in range(r))%4,
                                      sum(T[i][j]*gamma[i][1] for i in range(r))%4)
                                     for j in range(r) if ix[j])
                    hist=Counter(proj(gamma) for gamma in product(G,repeat=r))
                    assert len(hist)==len(G)**sum(ix)
                    assert set(hist.values())=={len(G)**(r-sum(ix))}
                    marginals+=1
    for r in range(1,20):
        for p in range(1,25):
            for u in range(25):
                s=u+2*p
                if s<2*r:continue
                for g in range(max(0,2*r-2*p),u+1):
                    assert u//2-p-g<=s//2-2*r
                    powers+=1
    print(f"Partial bases: {marginals} exact marginal-uniformity checks, {powers} broad integer normalization inequalities.")


def diagonal_control():
    D,G=roots(3);P=[x for x in G if len(set(orbit(x,3,D)))==3]
    f={x:((x[0]%3)+1,(x[1]%5)-2) for x in P}
    # Opposite columns, opposite amplitudes; equality forces same root, so
    # the exact distinct score is zero despite strictly positive full score.
    full=gsum(gmul(f[x],(f[y][0],-f[y][1])) for x in P for y in P if x==y)
    assert full==(sum(norm(z) for z in f.values()),0) and full[0]>0
    assert all(len(set(orbit(x,3,D)))==3 for x in P)
    print(f"Persistent diagonal negative control: {len(P)} genuine primitive toral roots, positive raw score {full[0]}, distinct score 0.")

if __name__=='__main__':
    shortest_lag_fibres();parseval();exact_mobius();partial_basis();diagonal_control()
