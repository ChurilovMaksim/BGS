#!/usr/bin/env python3
"""Exact Gaussian-integer complete Möbius partition vs independently rooted true-resolvent log.
Optional dense literal map control relies on the adjacent no-unit replay's constructor."""
from itertools import product, permutations, combinations
from functools import lru_cache
from collections import defaultdict, Counter
from math import factorial
import json
Z=(0,0);ONE=(1,0)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def scale(a,n):return (a[0]*n,a[1]*n)
def summ(it):
    v=Z
    for a in it:v=add(v,a)
    return v
def check(v,s):
    if not v:raise ArithmeticError(s)
def matmul(A,B):
    return [[summ(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return summ(A[i][i] for i in range(len(A)))
def one(n):return [[ONE if i==j else Z for j in range(n)] for i in range(n)]
@lru_cache(None)
def parts(s):
    if not s:return ((),)
    h=s[0];res=[]
    for p in parts(s[1:]):
        res.append(((h,),)+p)
        for j,g in enumerate(p):res.append(((h,)+g,)+p[:j]+p[j+1:])
    return tuple(res)
def refined(groups):
    for sets in product(*(parts(tuple(g)) for g in groups)):
        yield tuple(sorted(g for blockparts in sets for g in blockparts))
def assign(x):
    labels={}
    for i,c in enumerate(x):labels.setdefault(c,[]).append(i)
    return tuple(sorted(tuple(v) for v in labels.values()))
def kind(p,m):
    r=[]
    for g in p:
        if len(g)==1:continue
        if len(g)!=2 or not (g[0]<m<=g[1]):return 'bad',None
        r.append((g[0],g[1]-m))
    k=len(r)
    if not k:return 'discrete',0
    j=tuple(jj for ii,jj in sorted(r));ordr=tuple(sorted(range(k),key=lambda h:j[h]))
    d=tuple((ordr[(i+1)%k]-ordr[i])%k for i in range(k))
    if k<=2:return 'initial',k
    if all(v==1 for v in d):return 'forward',k
    if all(v==k-1 for v in d):return 'reverse',k
    return 'broken',k
@lru_cache(None)
def comps(n,k):
    if k==1:return ((n,),)
    return tuple((a,)+b for a in range(1,n-k+2) for b in comps(n-a,k-1))
def weak_replay(A,m):
    n=len(A);weights={};counts=Counter()
    for x in product(range(n),repeat=m):
        h=ONE
        for i in range(m):h=mul(h,A[x[(i+1)%m]][x[i]])
        weights[x]=h
    hist=defaultdict(lambda:Z)
    for x,ax in weights.items():
        for y,ay in weights.items():
            p=assign(x+y);hist[p]=add(hist[p],mul(ax,conj(ay)))
    # This upper-ideal zeta computation is completely independent of the product-of-powers transfer.
    weak=defaultdict(lambda:Z)
    for lam,v in hist.items():
        for p in refined(lam):weak[p]=add(weak[p],v)
    val=defaultdict(lambda:Z);abs_mu=0;tot=Z
    for p in parts(tuple(range(2*m))):
        mu=1
        for b in p:mu*=(-1)**(len(b)-1)*factorial(len(b)-1)
        key=kind(p,m);counts[key]+=1;av=scale(weak[p],mu);val[key]=add(val[key],av);tot=add(tot,av);abs_mu+=abs(mu)
    check(abs_mu==factorial(2*m),'all absolute partition Möbius factors')
    distinct=sum(1 for w in hist if len(w)==2*m);ext=summ(v for w,v in hist.items() if len(w)==2*m)
    check(tot==ext,'global injective Möbius')
    return val,counts,ext,abs_mu
def transfer_replay(A,m):
    n=len(A);I=one(n);powers=[I]
    for i in range(m):powers.append(matmul(powers[-1],A))
    cross={}
    for a,b,rev in product(range(1,m+1),range(1,m+1),range(2)):
        cross[a,b,rev]=[[mul(powers[a][i][j],conj(powers[b][j][i] if rev else powers[b][i][j])) for j in range(n)] for i in range(n)]
    v={}
    for k in range(1,m+1):
        for rev in range(2):
            c=Z
            for aa in comps(m,k):
                for bb in comps(m,k):
                    L=I
                    for a,b in zip(aa,bb):L=matmul(L,cross[a,b,rev])
                    c=add(c,tr(L))
            c=scale(c,m*m*(-1)**k);check(all(i%k==0 for i in c),'integer distinct rooted-match contributions');v[k,rev]=(c[0]//k,c[1]//k)
    return v
def exact(A,m):
    v,counts,ext,amu=weak_replay(A,m);x=transfer_replay(A,m)
    for k in range(1,m+1):
        if k<=2:check(x[k,0]==x[k,1]==v['initial',k],'doubled low-order correction')
        else:check(x[k,0]==v['forward',k] and x[k,1]==v['reverse',k],'two directed roots: exact factorial')
    good=summ(vv for (q,k),vv in v.items() if q in ('initial','forward','reverse'));bad=v['bad',None];broken=summ(vv for (q,k),vv in v.items() if q=='broken')
    full=v['discrete',0];diff=sub(full,ext);ld=scale(good,-1)
    check(sub(diff,ld)==scale(add(bad,broken),-1),'full minus extreme minus logdet signed remainder')
    return dict(N=len(A),m=m,all_partitions=sum(counts.values()),mobius_l1=amu,broken_matchings=sum(c for (q,k),c in counts.items() if q=='broken'),bad_partitions=counts['bad',None],full=full,extreme=ext,dihedral_transfer=ld,pure_or_high_block_remainder=scale(bad,-1),broken_remainder=scale(broken,-1),would_double_count_initials=scale(summ(v['initial',k] for k in range(1,min(2,m)+1)),-1))
def literal():
    import mpmath as mp
    from replay_native_no_unit_charge import literal_U
    mp.mp.dps=120;rows=[]
    for n,m in [(5,2),(7,3),(9,4)]:
        U=literal_U(n,mp);I=mp.eye(n);pw=[I]
        for j in range(m):pw.append(pw[-1]*U)
        ker={(a,b,t):mp.matrix(n,n) for a,b,t in product(range(1,m+1),range(1,m+1),range(2))}
        u=mp.ones(n,1)/mp.sqrt(n);Q=I-u*u.H;err=0
        for (a,b,t),M in ker.items():
            for i,j in product(range(n),repeat=2):M[i,j]=pw[a][i,j]*mp.conj(pw[b][j,i] if t else pw[b][i,j])
            if not t:
                d=pw[a-b] if a>=b else pw[b-a].H
                for i in range(n):
                    err=max(err,abs(sum(M[i,j] for j in range(n))-d[i,i]),abs(sum(M[j,i] for j in range(n))-d[i,i]))
        transfer=0;compressed=0;K01={}
        for k in range(1,m+1):
            for rv in range(2):
                cv=ct=0
                for aa in comps(m,k):
                    for bb in comps(m,k):
                        X=Y=I
                        for a,b in zip(aa,bb):
                            K=ker[a,b,rv];X=X*K
                            if not rv:Y=Y*(Q*K*Q)
                        cv+=mp.fsum(X[i,i] for i in range(n))
                        if not rv:ct+=mp.fsum(Y[i,i] for i in range(n))
                vv=m*m*(-1)**(k+1)*cv/k
                if k<=2:K01[k,rv]=vv
                if not rv or k>=3:transfer+=vv
                if rv and k>=3:compressed+=vv
                if not rv:compressed+=m*m*(-1)**(k+1)*ct/k
        for k in range(1,min(m,2)+1):err=max(err,abs(K01[k,0]-K01[k,1]))
        Tset={}
        for S in combinations(range(n),m):
            c=0
            for rest in permutations(S[1:]):
                i0=(S[0],)+rest;c+=mp.fprod(U[i0[(j+1)%m],i0[j]] for j in range(m))
            Tset[frozenset(S)]=m*c
        ext=mp.fsum(x*mp.conj(y) for s,x in Tset.items() for t,y in Tset.items() if not s&t);full=abs(mp.fsum(pw[m][i,i] for i in range(n)))**2
        for t in (ext,transfer,compressed):err=max(err,abs(mp.im(t)))
        check(err<mp.mpf('1e-95'),'literal conjugation, row/column and duplicate low-gap controls')
        rows.append(dict(N=n,m=m,dps=120,full=mp.nstr(full,14),extreme=mp.nstr(mp.re(ext),14),dihedral_transfer=mp.nstr(mp.re(transfer),14),compressed_plus_ramp=mp.nstr(m+mp.re(compressed),14),finite_mobius_remainder=mp.nstr(mp.re(full-ext-transfer),14),exact_identity_dps_residual=mp.nstr(err,5)))
    return rows
if __name__=='__main__':
    A=[[(2,0),(-1,1)],[(1,0),(0,1)]]
    B=[[(1,0),(0,1),(-1,0)],[(1,1),(0,-1),(1,0)],[(2,0),(-1,1),(0,1)]]
    C=[[((i+2*j+1)%3-1,(i*i+j+1)%3-1) for j in range(4)] for i in range(4)]
    Q4=[[(r,0) for r in row] for row in [[1,-1,-1,-1],[1,1,-1,1],[1,1,1,-1],[1,-1,1,1]]]
    values=[exact(M,m) for M,m in [(A,2),(A,4),(B,3),(B,4),(C,2),(C,4),(Q4,2)]]
    check(any(row['broken_remainder']!=Z for row in values),'non-dihedral remainder really nonzero on comparator')
    check(any(row['extreme']!=Z for row in values),'at least one nonzero extreme')
    print(json.dumps(dict(exact_gaussian_integer_numerators=values,actual_native=literal()),indent=2))
