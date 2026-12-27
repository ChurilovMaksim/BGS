if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import defaultdict
from math import gcd
def mulpoly(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
count=0
for d in range(2,9):
    for offset in range(1,5):
        roots=[F((j+offset)**2,offset**2) for j in range(d-1)]
        B=[F(1)]
        for x in roots:B=mulpoly(B,[-x,1])
        assert len(B)==d and all(B)
        # Gram of component-polynomial construction: diagonal norms and adjacent correlations; determinant rank via lower triangular coefficient array.
        G=[[F(0)]*(d+1) for _ in range(d+1)]
        for j,a in enumerate(B):
            G[j][j]+=abs(a);G[j+1][j+1]+=abs(a)
            G[j][j+1]+=a;G[j+1][j]+=a
        assert all(G[i][j]==0 for i in range(d+1) for j in range(d+1) if abs(i-j)>1)
        for x in roots:assert sum(G[j][j+1]*x**j for j in range(d))==0
        for x in [F(1,2),F(d*d+10)]:
            if x not in roots:assert sum(G[j][j+1]*x**j for j in range(d))!=0
        count+=1
print("sharp multiradius positive prescribed-radius constructions",count)
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
alphabet=list(product(range(-1,2), repeat=2)); count=flat=0
for n in range(2,5):
    for v in product(alphabet,repeat=n):
        if not any(x!=(0,0) for x in v):continue
        count+=1
        if all(sum(dot(v[j],v[j+l])*x**j for j in range(n-l))==0 for l in range(1,n) for x in (1,4)):
            flat+=1
            assert all(dot(v[i],v[j])==0 for i in range(n) for j in range(i+1,n))
            assert sum(x!=(0,0) for x in v)<=2
print("two-radius exhaustive Gaussian coefficient vectors",count,"flat",flat)
# Balanced spectrum and edge gaps exactly via cosine/sine-square congruence classification.
count=0
for N in range(3,130,2):
    for d in range(1,N):
        if gcd(d,N)!=1:continue
        # E_j=cos(2*pi*(4j+N)/(4N)); cosine equality iff phases equal/opposite mod 4N
        E=[min((4*j+N)%(4*N),(-(4*j+N))%(4*N)) for j in range(N)]
        assert len(set(E))==N
        # sin²(2π j/N+πd/N+π/4), angles mod π; cos double of it.
        D=[min((8*j+4*d+N)%(4*N),(-(8*j+4*d+N))%(4*N)) for j in range(N)]
        # double angle represented in units π/(2N) is 8j+4d+N, so cosine exact equality
        assert len(set(D))==N
        assert all(E[j]!=E[(j+d)%N] for j in range(N))
        assert len({frozenset((j,(j+d)%N)) for j in range(N)})==N
        count+=1
print("balanced exact simple-spectrum and distinct-gap tests",count)
# Gaussian integer arithmetic
def ga(a,b):return a[0]+b[0],a[1]+b[1]
def gm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gs(n,a):return n*a[0],n*a[1]
def gj(a):return a[0],-a[1]
def va(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mm(A,B):return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def inv(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def mp(A,n):
    if n<0:return mp(inv(A),-n)
    B=((1,0),(0,1))
    while n:
        if n&1:B=mm(B,A)
        A=mm(A,A);n//=2
    return B
def mv(A,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def wedge(v,w):return v[0]*w[1]-v[1]*w[0]
def conv(g,h):
    out=defaultdict(lambda:(0,0))
    for u,c in g.items():
        for v,d in h.items():out[va(u,v)]=ga(out[va(u,v)],gm(c,d))
    return dict(out)
A=((2,1),(1,1));v=(1,0);w=mv(A,v);z=va(v,w)
g={v:(1,0),neg(v):(1,0),w:(2,0),neg(w):(2,0),z:(1,0),neg(z):(1,0)}
Cg={mv(A,k):c for k,c in g.items()}
assert conv(conv(g,g),g)[(0,0)]==(24,0)
assert conv(conv(g,g),Cg)[(0,0)]==(4,0)
assert conv(conv(Cg,Cg),g)[(0,0)]==(16,0)
print("entire gauge cubic exact moments and derivative",24,4,16,3*(4-16))
# Direct bracket and sufficient exact orbit window copied mathematically from proof: eigen covector product =4b21 Q_B
# Norm bound for representatives makes all equality tests exhaustive.
def orbit_reps(A, keys):
    keys=set(keys);t=abs(A[0][0]+A[1][1]);B=A if A[0][0]+A[1][1]>0 else tuple(tuple(-x for x in row) for row in A)
    b=B[1][0];M=max(2*abs(b)*abs(x)+(abs(t-2*B[0][0])+t)*abs(y) for x,y in keys)
    J=1
    while 2**J<=F(M*M,4*abs(b)):J+=1
    out={}
    while keys:
        v=next(iter(keys));o={v}
        for B0 in (A,inv(A)):
            w=v
            for _ in range(J):
                w=mv(B0,w)
                if w in keys:o.add(w)
        r=min(o);out.update((w,r) for w in o);keys-=o
    return out
def h(A,g,r):
    out=defaultdict(lambda:(0,0));Ar=mp(A,r)
    for u,c in g.items():
        for v,d in g.items():
            w=mv(Ar,v);k=va(u,w)
            out[k]=ga(out[k],gs(-wedge(u,w),gm(c,d)))
    return {k:v for k,v in out.items() if k!=(0,0) and v!=(0,0)}
def orbit_sums(hh,rep):
    o=defaultdict(lambda:(0,0))
    for v,x in hh.items():o[rep[v]]=ga(o[rep[v]],x)
    return o
def corr(c,n,conj):
    s=(0,0)
    for i,x in enumerate(c):
        if 0<=i+n<len(c):s=ga(s,gm(x,gj(c[i+n]) if conj else c[i+n]))
    return s
rng=Random(1251);count=0;diag=0
As=[((2,1),(1,1)),((3,2),(4,3)),((-2,-1),(-1,-1))]
for A in As:
    for _ in range(22):
        c=[(rng.randrange(-2,3),rng.randrange(-2,3)) for i in range(5)]
        if not any(x!=(0,0) for x in c):continue
        v=(1,rng.randrange(-1,2));g={}
        for j,x in enumerate(c):
            w=mv(mp(A,j),v);g[w]=x;g[neg(w)]=gj(x)
        for r in range(1,5):
            hh=h(A,g,r)
            if not hh:continue
            # collect all reference frequencies for the predicted formula too
            pred={}
            for k in range(1,r+len(c)):
                w=mv(mp(A,k),v);D=wedge(v,w)
                for conj,sign,t in [(False,-1,va(v,w)),(True,1,va(v,neg(w)))]:
                    a=corr(c,k-r,conj);b=corr(c,k+r,conj)
                    q=gs(sign*D,ga(a,gs(-1,b)))
                    pred[t]=q;pred[neg(t)]=gj(q)
            rep=orbit_reps(A,set(hh)|set(pred));S=orbit_sums(hh,rep);T=orbit_sums(pred,rep)
            assert all(S[k]==T[k] for k in set(S)|set(T))
            count+=1
    for d in range(1,4):
        for a,b in [(1,1),(2,3),(-1,2)]:
            v=(1,0);w=mv(mp(A,d),v);g={v:(a,0),neg(v):(a,0),w:(0,b),neg(w):(0,-b)}
            hs=[h(A,g,r) for r in range(d+1,d+6)];rep=orbit_reps(A,set().union(*(set(hh) for hh in hs)));ss=[orbit_sums(hh,rep) for hh in hs]
            for i,S in enumerate(ss):
                for j,T in enumerate(ss):
                    D=lambda k:wedge(v,mv(mp(A,k),v));r=d+1+i
                    actual=sum(dot(x,T.get(k,(0,0))) for k,x in S.items())
                    expected=4*((a**4+b**4)*D(r)**2+a*a*b*b*(D(r+d)**2+D(r-d)**2)) if i==j else 0
                    assert actual==expected;diag+=1
print("single-orbit exact complex correlation identities",count,"quadrature covariance entries",diag)
# Weighted-Wiener explicit radius and protected orbit, exact rational perturbation across finite controls.
count=0
for A in As:
    for _ in range(24):
        V=set()
        while len(V)<6:
            u=(rng.randrange(-3,4),rng.randrange(-3,4))
            if u!=(0,0):V.update((u,neg(u)))
        p={u:(1,0) for u in V};decomp=defaultdict(list)
        for u in V:
            for v in V:
                w=mv(A,v);k=va(u,w)
                if k!=(0,0):decomp[k].append(wedge(u,w))
        rep=orbit_reps(A,decomp)
        sizes=defaultdict(int)
        for k in decomp:sizes[rep[k]]+=1
        k=next(k for k,v in decomp.items() if len(v)==1 and v[0]!=0 and sizes[rep[k]]==1)
        D=abs(decomp[k][0])
        # add small real-even perturbation at a higher harmonic, exact fractions.
        q=(rng.randrange(5,9),rng.randrange(5,9));r0={q:(1,0),neg(q):(1,0)}
        norm=lambda f,B:sum(sum(abs(x) for x in mv(B,v))*abs(z[0]) for v,z in f.items())
        I=((1,0),(0,1));P0=norm(p,I);PA=norm(p,A);e0raw=norm(r0,I);eAraw=norm(r0,A)
        eps=F(D,100*(1+P0*eAraw+PA*e0raw+e0raw*eAraw+D))
        rr={v:gs(eps,z) for v,z in r0.items()};g=p|rr
        e0=norm(rr,I);eA=norm(rr,A);E=P0*eA+e0*PA+e0*eA
        assert E<D
        hg=h(A,g,1);hp=h(A,p,1);rep=orbit_reps(A,set(hg)|set(hp)|{k})
        S=orbit_sums(hg,rep);T=orbit_sums(hp,rep)
        assert sum(abs(hg.get(v,(0,0))[0]-hp.get(v,(0,0))[0]) for v in set(hg)|set(hp))<=E
        assert abs(S[rep[k]][0])>=D-E
        assert sum(z[0]**2+z[1]**2 for z in S.values())>=2*(D-E)**2
        count+=1
print("exact weighted-Wiener protected-orbit cases",count)
