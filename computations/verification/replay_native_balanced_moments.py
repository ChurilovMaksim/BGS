#!/usr/bin/env python3
"""Exact independent multicircle bijection, color packing, and literal phase-cubature controls."""
from itertools import product, permutations
from collections import defaultdict, Counter
from math import factorial, prod, comb
import json, random

def ck(x,t):
    if not x: raise ArithmeticError(t)
Z=(0,0);I=(1,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sc(a,t):return a[0]*t,a[1]*t
def cj(a):return a[0],-a[1]
def n2(a):return a[0]**2+a[1]**2
def sm(a):
    s=Z
    for x in a:s=add(s,x)
    return s
def pr(a):
    v=I
    for x in a:v=mul(v,x)
    return v
def cycles(word,sizes):
    k=0
    for m in sizes:
        yield word[k:k+m];k+=m
def arcs(w,cs):
    for c in cycles(w,cs):
        for a,b in zip(c,c[1:]+c[:1]):yield a,b
def edges(w,cs):return {tuple(sorted((a,b))) for a,b in arcs(w,cs)}
def matmul(a,b):
    return [[sm(mul(a[i][k],b[k][j]) for k in range(len(a))) for j in range(len(a))] for i in range(len(a))]
def trpow(a,k):
    b=a
    for t in range(k-1):b=matmul(b,a)
    return sm(b[i][i] for i in range(len(a)))

def exact_case(n,u,v,seed):
    U=[[((i*i+3*j+seed+2*i*j)%5-2,(i+2*j*j+3*seed)%5-2) for j in range(n)] for i in range(n)]
    def coefs(sz):
        w={};T=defaultdict(lambda:Z)
        for x in product(range(n),repeat=sum(sz)):
            a=pr(U[b][i] for i,b in arcs(x,sz));o=tuple(x.count(i) for i in range(n));w[x]=a;T[o]=add(T[o],a)
        return w,T
    wu,tu=coefs(u);wv,tv=coefs(v);K=sum(u)
    cf={a:mul(tu[a],cj(tv[a])) for a in tu.keys()&tv.keys()}
    lval=sm(cf.values());gn=sm(sc(z,prod(factorial(k) for k in a)) for a,z in cf.items())
    rep=lambda C: sum(prod(factorial(j) for j in a)*n2(z) for a,z in C.items() if max(a)>1)
    ck(n2(sub(gn,lval))<=rep(tu)*rep(tv),'mixed signed Wick-to-once Cauchy with separately positive masses')
    if K!=sum(v):ck(lval==gn==Z,'unequal total exact phase vanishing');return dict(n=n,u=u,v=v,seed=seed,unequal_totals=True)
    orig=tuple(range(K));eu=edges(orig,u);sol=Z;zero=Z;nc=0;zcount=0
    for p in permutations(orig):
        if any(c[0]!=min(c) for c in cycles(p,v)):continue
        val=sm(mul(a,cj(wv[tuple(x[i] for i in p)])) for x,a in wu.items());sol=add(sol,val);nc+=1
        if eu==edges(p,v):zero=add(zero,val);zcount+=1
    ck(sc(sol,prod(v))==gn,'all-bijection signed Wick identity for multicircle groups')
    P=[[(n2(u0),0) for u0 in row] for row in U];B=[[mul(U[i][j],cj(U[j][i])) for j in range(n)] for i in range(n)]
    expected=I if sorted(u)==sorted(v) else Z;expectedcount=1 if sorted(u)==sorted(v) else 0
    if expected!=Z:
        for t,k in Counter(u).items():
            f=sc(add(trpow(P,t),trpow(B,t)),t)
            expected=mul(expected,sc(pr([f]*k),factorial(k)));expectedcount*=factorial(k)*(2*t)**k
    ck(sc(zero,prod(v))==expected and zcount*prod(v)==expectedcount,'complete root/orientation/multiplicity d=0 including unequal cycle lists')
    return dict(n=n,u=u,v=v,seed=seed,root_reduced_bijections=nc,zero_defect_bijections=zcount*prod(v),once=list(lval),Wick=list(gn),zero_defect_signed=list(expected))

def colorcheck(one,two,L,avoid):
    C=sorted((one-two));d=len(C);near=[{i} for i in range(L)]
    for i,j in one|two:near[i].add(j);near[j].add(i)
    for i,j in C:
        T=near[i]|near[j];touch={e for e in one if e[0] in T or e[1] in T}
        internal=sum(1 for a,b in one if a in T and b in T)
        ck(len(T)<=8 and internal>=3 and len(touch)<=13,'13 candidates including the selected edge')
    av=set(avoid);V={e for e in C if set(e).isdisjoint(av)}
    ck(d-len(V)<=2*len(av),'only two plus candidate edges per marked slot')
    adj={e:{f for f in V if e!=f and (near[e[0]]|near[e[1]]).intersection(f)} for e in V}
    left=set(V);colors={}
    while left:
        e=max(left,key=lambda a:(len({colors[b] for b in adj[a] if b in colors}),len(adj[a]),a))
        used={colors[b] for b in adj[e] if b in colors};j=0
        while j in used:j+=1
        colors[e]=j;left.remove(e)
    ck(max(colors.values(),default=-1)<12,'independent explicit <=12-coloring for this instance')
    groups=Counter(colors.values());w=max(groups.values(),default=0)
    ck(12*w>=d-2*len(av) and all(colors[e]!=colors[f] for e in V for f in adj[e]),'pinned induced matching lower bound')
    return len(V),1+max(colors.values(),default=-1),w,max((len(x) for x in adj.values()),default=0)

def geometry():
    rng=random.Random(1373402);geos=0;vertices=0;mx=Counter();hist=Counter()
    for u,v in [((14,),(14,)),((14,15),(29,)),((17,19),(14,22)),((14,14,14),(21,21)),((43,),(43,)),((51,53),(104,)),((35,35,34),(52,52))]:
        l=sum(u);base=tuple(range(l));first=edges(base,u)
        for q in range(90):
            t=list(base)
            if q%3:rng.shuffle(t)
            else:
                for _ in range(q%11):a,b=rng.sample(range(l),2);t[a],t[b]=t[b],t[a]
            other=edges(tuple(t),v)
            for hp in (0,1,2,min(6,l)):
                av=rng.sample(range(l),hp);n,k,w,delta=colorcheck(first,other,l,av);geos+=1;vertices+=n
                mx['colors']=max(mx['colors'],k);mx['induced_matching']=max(mx['induced_matching'],w);mx['conflict_degree']=max(mx['conflict_degree'],delta)
                hist[len(first-other)]+=1
    return dict(pinned_multicycle_graphs=geos,total_exclusive_candidates_colored=vertices,maxima=dict(mx),defect_counts=dict(hist))

def native(N,css):
    import mpmath as mp
    mp.mp.dps=145;tau=mp.mpf('1e-80');iv=pow(8,-1,N);hv=pow(2,-1,N)
    z=[mp.exp(2j*mp.pi*i/N) for i in range(N)]
    M=mp.matrix([[z[-iv*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)]);A=mp.zeros(N)
    rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(N):
        q=mp.mpf(j)/N;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+hv)/N);A[j,(j+1)%N]+=a;A[(j+1)%N,j]+=mp.conj(a)
    U=mp.expm(1j*N*tau*A)*M; clockset={m for u,v in css for m in (*u,*v)}
    tbl={}
    for m in clockset:
        c=defaultdict(lambda:mp.mpc(0))
        for x in product(range(N),repeat=m):
            a=mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m));c[tuple(x.count(t) for t in range(N))]+=a
        tbl[m]=c
    def conv(u):
        a={(0,)*N:1}
        for m in u:
            c=defaultdict(lambda:mp.mpc(0))
            for o,z0 in a.items():
                for p,z1 in tbl[m].items():c[tuple(i+j for i,j in zip(o,p))]+=z0*z1
            a=c
        return a
    maxL=max(max(sum(u),sum(v)) for u,v in css);k=maxL+1;zz=[mp.exp(2j*mp.pi*j/k) for j in range(k)]
    val=[mp.mpc(0) for _ in css];qcount=0
    ck(all(sum(u)==sum(v) for u,v in css),'global gauge fixing only for equal total')
    for grid in product(range(k),repeat=N-1):
        D=mp.diag([1]+[zz[i] for i in grid]);V=D*U;t=mp.eye(N);f={}
        for m in range(1,max(clockset)+1):
            t=t*V
            if m in clockset:f[m]=sum(t[j,j] for j in range(N))
        for i,(u,v) in enumerate(css):val[i]+=mp.fprod(f[a] for a in u)*mp.conj(mp.fprod(f[b] for b in v))
        qcount+=1
    rows=[]
    for i,(u,v) in enumerate(css):
        cu=conv(u);cv=conv(v);exact=sum(cu[x]*mp.conj(cv[x]) for x in cu.keys()&cv.keys())
        err=abs(exact-val[i]/qcount)
        ck(err<mp.mpf('1e-115'),'native actual powers phase grid vs exact occupation polynomials')
        rows.append(dict(u=u,v=v,residual=mp.nstr(err,6),unscaled_once=[mp.nstr(exact.real,8),mp.nstr(exact.imag,8)]))
    return dict(N=N,tau='1e-80',dps=145,root_grid=k,independent_diagonals=qcount,native_histories=sum(N**m for m in clockset),cases=rows)

if __name__=='__main__':
    cases=[(2,(3,3),(6,)),(3,(3,3),(3,3)),(2,(3,4),(4,3)),(2,(4,4),(8,)),(2,(4,4),(4,4)),(3,(3,),(4,)),(3,(3,),(3,))]
    print(json.dumps(dict(geometry=geometry(),exact=[exact_case(n,u,v,s) for n,u,v in cases for s in (1,2)],native=[
        native(3,[((3,3),(6,)),((3,3),(3,3)),((3,4),(4,3)),((4,),(4,))]),
        native(5,[((3,),(3,)),((4,),(4,))])]),indent=2))
