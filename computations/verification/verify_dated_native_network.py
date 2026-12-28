#!/usr/bin/env python3
"""Exact finite controls: dated tree inversion, dual indices, extra constraints,
shortest-lag doublet kernels, full fusion/union, and residual graph powers.
These test finite algebra, not the physical pressure or full BGS limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from functools import reduce
from math import gcd
import random

L=((3,-4),(-2,3)); I=((1,0),(0,1)); Li=((3,4),(2,3))
Z=(0,0)
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mp(n):
    A=L if n>=0 else Li
    B=I
    for _ in range(abs(n)):B=mm(A,B)
    return B
def ma(A,B):return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(A,B))
def sm(c,A):return tuple(tuple(c*a for a in u) for u in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,x,P=4):return tuple(sum(a*b for a,b in zip(u,x))%P for u in A)
def add(a,b,P=4):return tuple((a0+b0)%P for a0,b0 in zip(a,b))
def neg(a,P=4):return tuple(-a0%P for a0 in a)
def gs(xs,P=4):return reduce(lambda a,b:add(a,b,P),xs,Z)
def za(a,b):return tuple(x+y for x,y in zip(a,b))
def zm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zprod(xs):return reduce(zm,xs,(1,0))
def zsum(xs):return reduce(za,xs,Z)
def norm2(a):return sum(x*x for x in a)
def char(u,x):return ((1,0),(0,1),(-1,0),(0,-1))[sum(a*b for a,b in zip(u,x))%4]
def conj(z):return (z[0],-z[1])
G=list(product(range(4),repeat=2))
Gm={m:[x for x in G if mv(mp(m),x)==x] for m in range(1,9)}
P_m={m:[x for x in Gm[m] if not any(x in Gm[d] for d in range(1,m))] for m in Gm}
def c_mat(edges,dates,v):
    # edges are oriented, positive coefficient at source, negative at target.
    zero=((0,0),(0,0))
    return [[sm(1,mp(dates[j][0])) if u==a else
             sm(-1,mp(dates[j][1])) if u==b else zero
             for j,(a,b) in enumerate(edges)] for u in range(1,v)]
def fwd(C,x,P=4):return tuple(gs((mv(B,a,P) for B,a in zip(row,x)),P) for row in C)
def dual(C,us):
    return [gs((mv(tuple(zip(*B)),u) for B,u in zip(col,us))) for col in zip(*C)]
def fft(f):return {u:zsum(zm(v,conj(char(u,x))) for x,v in f.items()) for u in G}
def gauss(rng):return rng.randrange(-2,3),rng.randrange(-2,3)
def image_index(C,cols,carriers):
    # A character on subgroup is represented by its list of exact phase exponents.
    code=lambda u,K:tuple(sum(a*b for a,b in zip(u,x))%4 for x in K)
    im={tuple(code(dual(C,us)[j],carriers[j]) for j in cols)
        for us in product(G,repeat=len(C))}
    full=1
    for j in cols:full*=len(carriers[j])
    assert full%len(im)==0
    return full//len(im)

def tree_and_constraints():
    rng=random.Random(9217); bi=checks=unions=0
    for trial in range(12):
        # A tree of three vertices with two signed copies and independent dates.
        edges=[(0,1),(1,2),(1,0),(2,1)]
        C=c_mat(edges,[(rng.randrange(-14,15),rng.randrange(-14,15)) for _ in edges],3)
        B1=(0,1);B2=(2,3)
        for B in (B1,B2):
            D=[[row[j] for j in B] for row in C]
            assert len({fwd(D,x) for x in product(G,repeat=2)})==len(G)**2
            bi+=1
        carriers=[rng.choice([Gm[1],Gm[2]]) for _ in edges]
        for B in (B1,B2):assert image_index(C,B,carriers)==1
        fs=[{x:gauss(rng) for x in K} for K in carriers]
        hats=[fft(f) for f in fs]
        eta=fwd(C,tuple(rng.choice(K) for K in carriers))
        # Added arbitrary 2x2 integer blocks: do not necessarily commute with L.
        T=[tuple(tuple(rng.randrange(-2,3) for _ in range(2)) for _ in range(2)) for _ in edges]
        zeta=fwd([T],tuple(rng.choice(K) for K in carriers))[0]
        direct0=direct1=direct_union=Z
        records=[]
        for x in product(*carriers):
            coef=zprod(f[y] for f,y in zip(fs,x))
            if fwd(C,x)==eta:
                direct0=za(direct0,coef)
                records.append((x,coef))
                if fwd([T],x)[0]==zeta:direct1=za(direct1,coef)
        for extra in (False,True):
            CC=C+([T] if extra else []);ee=eta+((zeta,) if extra else ())
            direct=direct1 if extra else direct0
            s=Z
            for us in product(G,repeat=len(CC)):
                omega=zprod(char(u,x) for u,x in zip(us,ee))
                piece=zm(omega,zprod(h[u] for h,u in zip(hats,dual(CC,us))))
                s=za(s,piece)
            assert s==tuple(v*len(G)**len(CC) for v in direct)
            squared=1
            for f in fs:squared*=sum(norm2(v) for v in f.values())
            assert norm2(direct)<=squared
            checks+=1
        # A genuinely overlapping union via an independent added row;
        # direct signed union must agree with exact inclusion-exclusion.
        T2=list(T);T2[0]=ma(T2[0],I)
        z2=next((fwd([T2],x)[0] for x,_ in records),Z)
        a=b=ab=u=Z
        for x,w in records:
            A=fwd([T],x)[0]==zeta;B=fwd([T2],x)[0]==z2
            if A:a=za(a,w)
            if B:b=za(b,w)
            if A and B:ab=za(ab,w)
            if A or B:u=za(u,w)
        assert za(za(a,b),(-ab[0],-ab[1]))==u
        unions+=1
    print(f"Dated trees: {bi} exact block basis bijections, {checks} Gaussian-integer Fourier/physical sums with arbitrary extra affine constraints and squared-L2 bounds; {unions} exact union checks.")

def indices():
    rng=random.Random(8114); count=0; strict=0
    for _ in range(150):
        c1,c2=(rng.choice([1,2,3,4,5,6,8]) for j in range(2))
        A=sm(c1,mp(rng.randrange(-9,10)));B=sm(c2,mp(rng.randrange(-9,10)))
        C=[[A,B]]
        carriers=[rng.choice([Gm[1],Gm[2]]) for j in range(2)]
        ix=[image_index(C,[j],carriers) for j in range(2)]
        assert ix[0]<=abs(det(A)) and ix[1]<=abs(det(B))
        strict+=int(ix[0]>1 or ix[1]>1)
        fs=[{x:gauss(rng) for x in K} for K in carriers]
        zeta=rng.choice(G)
        raw=zsum(zprod(f[y] for f,y in zip(fs,x)) for x in product(*carriers) if fwd(C,x)==(zeta,))
        bound=ix[0]*ix[1]
        for f in fs:bound*=sum(norm2(w) for w in f.values())
        assert norm2(raw)<=bound
        count+=1
    assert strict>0
    print(f"Nonunimodular carrier index: {count} exact bounds ({strict} indices genuinely >1).")

def toral_kernel(A,B):
    # gcd of maximal minors of the stacked 4x2 integer matrix = finite toral kernel size
    return reduce(gcd,(abs(det((u,v))) for u,v in combinations(A+B,2)),0)
def shortest_kernel():
    checks=zero=0
    for m in range(2,81):
        M=mp(m);A=ma(M,sm(-1,I));Dm=abs(det(A));trace=M[0][0]+M[1][1]
        assert Dm==trace-2
        for d in range(m):
            for eps in (-1,1):
                B=ma(I,sm(eps,mp(d)))
                K=toral_kernel(A,B)
                if eps==-1 and d==0:assert K==Dm;zero+=1
                else:
                    # lambda^m > trace(L^m)-1. Entire squared estimate exact integer.
                    assert K<Dm
                    assert K*K<=16*(trace-1)
                    if eps==-1: assert K==abs(det(ma(mp(gcd(m,d)),sm(-1,I))))
                    elif d==0:assert K<=4
                    elif 2*d==m:assert K<=abs(det(B))
                    else:assert K<=abs(det(ma(mp(gcd(m,2*d)),sm(-1,I))))
                checks+=1
    print(f"Toral doublet kernels: {checks} exact stacked Smith-minor gcd computations; {zero} zero-map cases; all nonzero maps satisfy exponential bound.")

def partitions(xs):
    if not xs:yield ();return
    a,*rest=xs
    for p in partitions(rest):
        yield ((a,),)+p
        for j in range(len(p)):
            yield p[:j]+((a,)+p[j],)+p[j+1:]
def fusion():
    rng=random.Random(1729); checks=0; nonempty=0; selected=0
    from math import factorial
    for trial in range(16):
        # Four roots at heterogeneous periods 1 and 2, all genuine primitive on this grid.
        ms=[rng.randrange(1,3) for j in range(4)]
        carriers=[P_m[m] for m in ms]
        fs=[{x:gauss(rng) for x in K} for K in carriers]
        edges=[(0,1),(1,2),(1,0),(2,1)]
        C=c_mat(edges,[(rng.randrange(-9,10),rng.randrange(-9,10)) for _ in edges],3)
        eta=fwd(C,tuple(rng.choice(K) for K in carriers))
        rows=[]
        for x in product(*carriers):
            if fwd(C,x)==eta:
                orbit=[min(mv(mp(t),y) for t in range(m)) for m,y in zip(ms,x)]
                rows.append((x,orbit,zprod(f[y] for f,y in zip(fs,x))))
        literal=zsum(w for _,o,w in rows if len(set(o))==4)
        total=Z; nonempty+=bool(rows); selected+=sum(len(set(o))==4 for _,o,_ in rows)
        for p in partitions(tuple(range(4))):
            direct=zsum(w for _,o,w in rows if all(len({o[j] for j in B})==1 for B in p))
            fused=Z
            if all(len({ms[j] for j in B})==1 for B in p):
                anchors=[B[0] for B in p]
                laglists=[list(product(range(ms[B[0]]),repeat=len(B)-1)) for B in p]
                for Lags in product(*laglists):
                    for ys in product(*(carriers[j] for j in anchors)):
                        x=[None]*4
                        for B,ts,y in zip(p,Lags,ys):
                            for j,t in zip(B,(0,)+ts):x[j]=mv(mp(t),y)
                        if fwd(C,x)==eta:
                            fused=za(fused,zprod(f[y] for f,y in zip(fs,x)))
            assert fused==direct
            mcoeff=1
            for B in p:mcoeff*=(-1)**(len(B)-1)*factorial(len(B)-1)
            total=za(total,tuple(mcoeff*w for w in fused));checks+=1
        assert total==literal
    assert nonempty==16 and selected>0
    print(f"Primitive orbit fusion: {checks} independent literal-vs-all-lag partition checks, 16 full Mobius distinct sums, {selected} distinct tuples.")

def residual():
    rng=random.Random(2114);checks=0
    for _ in range(600):
        v=rng.randrange(2,10)
        edges=[(a,rng.randrange(a)) for a in range(1,v)]
        edges += [tuple(rng.sample(range(v),2)) for j in range(rng.randrange(12))]
        edgecounts={}
        for a,b in edges:
            key=tuple(sorted((a,b)));edgecounts[key]=edgecounts.get(key,0)+1
        slots=[(key,z) for key,k in edgecounts.items() for _ in range(k) for z in [-1,1]]
        # Pair arbitrary opposite orientations within any class, not necessarily original copy.
        q=0
        for key in edgecounts:
            k=rng.randrange(edgecounts[key]+1);q+=k
            for _ in range(k):
                slots.remove((key,-1));slots.remove((key,1))
        assert all(slots.count((key,1))==slots.count((key,-1)) for key in edgecounts)
        remain=[key for key,z in slots if z==1]
        assert len(remain)==len(edges)-q
        labels=list(range(v))
        for a,b in remain:
            x,y=labels[a],labels[b]
            labels=[x if z==y else z for z in labels]
        c=len(set(labels))
        assert c-1<=q
        assert -q+len(remain)-2*(v-c)<=len(edges)-2*(v-1)
        checks+=1
    print(f"Residual parallel graphs: {checks} exact opposite-pair deletions, orientation parity, forest rank and exponent.")

if __name__=="__main__":
    tree_and_constraints();indices();shortest_kernel();fusion();residual()
