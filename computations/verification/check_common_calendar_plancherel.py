#!/usr/bin/env python3
"""Exact finite controls: grouped Fourier accounting and length-triggered masks.
Finite synthetic Fourier vectors are only normalization controls, not physical
amplitudes. Native torus enumeration below computes real centered carry words.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product, combinations
from collections import Counter
import json
from math import gcd, factorial

ZERO=(Q(0),Q(0))
ONE=(Q(1),Q(0))
ROOT=(ONE,(Q(0),Q(1)),(-Q(1),Q(0)),(Q(0),-Q(1)))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def sumg(xs):return (sum(z[0] for z in xs),sum(z[1] for z in xs)) if isinstance(xs,list) else sumg(list(xs))
def norm2(a):return a[0]*a[0]+a[1]*a[1]
def scale(a,c):return (a[0]*c,a[1]*c)
G=list(product(range(4),repeat=2))
def gp(x,y):return tuple((a+b)%4 for a,b in zip(x,y))
def gneg(x):return tuple((-a)%4 for a in x)
def gs(x,y):return gp(x,gneg(y))
def chi(a,x):return ROOT[sum(v*w for v,w in zip(a,x))%4]
def root_ft(v):return {a:sumg(mul(v[x],chi(gneg(a),x)) for x in G) for a in G}
def normalized_ft(v):return {a:scale(z,Q(1,len(G))) for a,z in root_ft(v).items()}
def inv_coeff(c):return {a:sumg(mul(c[x],chi(a,x)) for x in G) for a in G}
def comp_corr(v,w):return {a:sumg(mul(v[gp(x,a)],conj(w[x])) for x in G) for a in G}
def en(v,labels):return sum(norm2(v[x]) for x in labels)

def fourier_controls():
    # Direct actual finite convolution and exact Gaussian-rational character sums.
    beta={x:(Q((3*x[0]+2*x[1])%7-3),Q((x[0]+4*x[1])%5-2)) for x in G}
    root=root_ft(beta)
    F={a:(norm2(root[a]),Q(0)) for a in G}
    C=comp_corr(beta,beta)
    # Sign reversal depends only on the chosen root transform; here direct
    # C(a) has positive character in its recovery from F.
    assert C=={a:normalized_ft(F)[gneg(a)] for a in G}
    assert norm2(ONE)==1
    assert en(C,G)==en(F,G)/len(G)

    # Work in C(a) coefficient convention. Use exact synthetic cutoff error,
    # and common projections agreeing on overlapping selected calendars.
    S=set(G)-{(0,0),(2,2)}
    err={a:(Q((sum(a)%3)-1,7),Q((a[0]-a[1]),9)) for a in G}
    cut={a:sub(C[a],err[a]) for a in G}
    covers=[{x for x in S if x[0]<2},{x for x in S if (x[0]+x[1])%3==0},
            {x for x in S if x[0]>=2}]
    assert set.union(*covers)==S
    fproj=[]
    for i,cv in enumerate(covers):
        c={a:cut[a] if a in cv else ZERO for a in G};c[(0,0)]=ONE
        fproj.append(inv_coeff(c))
    for f,cv in zip(fproj,covers):
        ff=normalized_ft(f)
        assert all(ff[a]==cut[a] for a in cv)
        assert ff[(0,0)]==ONE
    E=en(inv_coeff(err),G)/len(G)
    assert E==en(err,G)
    for order in __import__("itertools").permutations(range(3)):
        taken=set();groups={}
        for i in order:
            groups[i]=covers[i]-taken;taken|=covers[i]
        assert taken==S and sum(map(len,groups.values()))==len(S)
        energy=sum(en(cut,grp) for grp in groups.values())
        exact=sum(en({x:sub(fproj[i][x],ONE) for x in G},G)/len(G)
                  for i in groups if groups[i])
        sup=sum(max(norm2(sub(fproj[i][x],ONE)) for x in G)
                for i in groups if groups[i])
        assert energy==en(cut,S)<=exact<=sup
        # Triangle quadratic surrogate followed by Cauchy; no floating roots.
        assert en(C,S)<=2*en(cut,S)+2*E
    # Pure signed sums on cover members do NOT determine their union.
    z=[1,-1,1]
    assert sum(z[:2])==sum(z[1:])==0 and sum(z)!=0

    # Exact inclusion/exclusion of imprimitive shore P (synthetic). Convolution
    # cap follows by Plancherel, with the full transform unnormalized.
    I={x:beta[x] if (x[0]+x[1])%2==0 else ZERO for x in G}
    prim={x:sub(beta[x],I[x]) for x in G}
    R1=comp_corr(I,beta);R2=comp_corr(beta,I);R3=comp_corr(I,I);P=comp_corr(prim,prim)
    assert all(sub(C[a],P[a])==sub(add(R1[a],R2[a]),R3[a]) for a in G)
    assert en(R1,G)<=max(norm2(root[a]) for a in G)*en(I,G)
    assert en(R2,G)<=max(norm2(root[a]) for a in G)*en(I,G)
    return dict(orderings=6,gaussian_rational_characters=len(G),finite_error_squared=str(E))

def entrance(w,L):
    m=len(w)
    X=[0]*m
    if not any(w):return tuple(X)
    for j in range(m):
        if not w[j-1] or w[j]:continue
        ell=0
        while not w[(j+ell)%m]:ell+=1
        if ell>=L:X[j]=ell
    return tuple(X)

def subset_vectors(X):
    # Dict indexed by bitmask of actual positive coordinates only.
    ix=[j for j,x in enumerate(X) if x]
    vs={}
    for s in range(1<<len(ix)):
        row=[0]*len(X)
        for k,j in enumerate(ix):
            if (s>>k)&1:row[j]=X[j]
        vs[s]=tuple(row)
    return vs

def mobius_controls():
    cnt=terms=0;zero_entrance=0;masks=0
    for m in range(1,10):
        for w in product((False,True),repeat=m):
            for L in range(1,m+1):
                X=entrance(w,L)
                active=[(i,x) for i,x in enumerate(X) if x]
                occupied=[(i+t)%m for i,x in active for t in range(x)]
                assert len(occupied)==len(set(occupied))==sum(X)
                assert len(occupied)+len(active)<=m
                assert all(not w[(i+t)%m] for i,x in active for t in range(x))
                assert all(w[i-1] and w[(i+x)%m] for i,x in active)
                if not any(w):assert not active;zero_entrance+=1
                vs=subset_vectors(X)
                for T in (1,max(1,m//2),m,m+1):
                    f={s:0 if sum(v)<T else (sum((j+3)*x for j,x in enumerate(v))%11)-5
                       for s,v in vs.items()}
                    G={}
                    for s in vs:
                        t=s;total=0
                        while True:
                            total+=(-1 if (s.bit_count()-t.bit_count())%2 else 1)*f[t];terms+=1
                            if not t:break
                            t=(t-1)&s
                        assert abs(total)<=5*(1<<s.bit_count())
                        if sum(vs[s])<T:assert total==0
                        G[s]=total
                    assert sum(G.values())==f[max(vs)]
                    cnt+=1
    return dict(mask_controls=cnt,mobius_summands=terms,zero_words=zero_entrance)

def nat_native(m):
    A=((3,-4),(-2,3))
    def mv(a,x):return tuple(sum(u*v for u,v in zip(row,x)) for row in a)
    def mm(a,b):return tuple(tuple(sum(u*v for u,v in zip(row,c)) for c in zip(*b)) for row in a)
    B=((1,0),(0,1))
    for _ in range(m):B=mm(B,A)
    z=((B[0][0]-1,B[0][1]),(B[1][0],B[1][1]-1))
    D=abs(z[0][0]*z[1][1]-z[0][1]*z[1][0])
    generator=((z[1][1],-z[1][0]),(-z[0][1],z[0][0]))
    def add(a,b):return tuple((u+v)%D for u,v in zip(a,b))
    def sub(a,b):return tuple((u-v)%D for u,v in zip(a,b))
    def step(x):return tuple(u%D for u in mv(A,x))
    def cen(x):return tuple(u-D if 2*u>=D else u for u in x)
    def it(x,j):
        for _ in range(j):x=step(x)
        return x
    P=[(0,0)];seen=set(P)
    for p in P:
        for v in generator:
            y=add(p,v)
            if y not in seen:seen.add(y);P.append(y)
    assert len(P)==D
    W={}
    for p in P:
        x=p;mask=0
        for t in range(m):
            y=step(x);digit=tuple(v-u for u,v in zip(mv(A,cen(x)),cen(y)))
            assert all(d%D==0 for d in digit)
            if any(digit):mask|=1<<t
            x=y
        assert x==p
        W[p]=mask
    return P,W,D,add,sub,it

def native_controls():
    counts=0;kernel_checks=0;actual_mobius=0;mass_examples=[]
    for m in range(1,7):
        G,W,D,add,sub,it=nat_native(m)
        word_samples=set(W.values());q=(1<<m)-1
        for a,w in W.items():
            X=entrance(tuple(bool(w>>j&1) for j in range(m)),2)
            assert all(not (w>>((j+t)%m)&1) for j,b in enumerate(X) for t in range(b))
            actual_mobius+=1
        if m==1:continue
        # Kernel quotient check for every lag, all exact offsets at chosen calendars.
        for j in range(1,m):
            g=gcd(j,m);k=m//g
            ker=Counter(sub(it(x,j),x) for x in G)
            Gg=sum(it(x,g)==x for x in G)
            assert set(ker.values())=={Gg}
            P={}
            for x in G:
                y=(0,0)
                for v in range(k):y=add(y,it(x,v*g))
                P[x]=y
            assert set(ker)=={x for x in G if P[x]==(0,0)}
            kernel_checks+=1
            es=list(range(q+1)) if m<=4 else [0,1,(1<<g)|1,q//3,q]
            for E in es:
                B=m-E.bit_count()
                eligible={x for x,w in W.items() if not (w&~E)}
                preimage=sum(n for x,n in ker.items() if x in eligible)
                assert preimage==Gg*sum(P[x]==(0,0) for x in eligible)
                active=m-B;rank=len({i%g for i in range(m) if E>>i&1})
                assert k*rank>=active
                assert 2*(g+active-rank-m)<=-B
                counts+=1
                if m==6 and E==(1<<g)|1 and j==g:
                    mass_examples.append(dict(m=m,g=g,E=E,count=preimage))
    return dict(kernel_checks=kernel_checks,same_orbit_controls=counts,
                actual_periodic_words=actual_mobius,native_examples=mass_examples)

def rational_margins():
    # Prove H<1763/1000 using lower Taylor and sqrt2<1414214/10^6.
    h=Q(1763,1000);upper_lam=3+2*Q(1414214,1000000)
    assert Q(1414214,1000000)**2>2
    assert sum(h**j/factorial(j) for j in range(18))>upper_lam
    x=Q(23,10)
    expupper=sum(x**j/factorial(j) for j in range(15))+x**15/factorial(15)/(1-x/16)
    assert expupper<10
    b=Q(299,10);e=Q(97,100);D=Q(15,4);rho=Q(1,2000)
    a=(1-e)*b-e*h/2
    a2=a-46*rho
    c=Q(3225,1000)-D*e*h/2
    assert a>Q(419,10000) and a2>Q(18,1000) and c>Q(185,10000)
    C0=100
    assert b*C0/2>71
    assert Q(3225,1000)-Q(21*5,C0)>2
    return dict(root_l1_gap=str(a),dispersed_root_gap=str(a2),cut_gap=str(c))

if __name__=="__main__":
    print(json.dumps({**fourier_controls(),**mobius_controls(),**native_controls(),**rational_margins()},
                     sort_keys=True,indent=2))
