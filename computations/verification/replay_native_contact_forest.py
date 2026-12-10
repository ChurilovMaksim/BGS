#!/usr/bin/env python3
"""Independent exact affine-poset and finite Gauss controls plus literal nonlinear signed path checks."""
from fractions import Fraction as Q
from math import comb,factorial,gcd,prod
from itertools import product,combinations
from collections import Counter,defaultdict
import json

def ck(p,t):
    if not p:raise ArithmeticError(t)
def parts(n):
    if n==0:yield ();return
    for p in parts(n-1):
        yield p+(len(set(p)),)
        for k in range(len(set(p))):yield p+(k,)
def normp(a):
    s={};return tuple(s.setdefault(x,len(s)) for x in a)
def refine(p,q):
    b={}
    for i,x in enumerate(p):
        if b.setdefault(x,q[i])!=q[i]:return False
    return True
def mu0(p):return prod((-1)**(v-1)*factorial(v-1) for v in Counter(p).values())

def poset(N,n,edges):
    pts=[(0,)+v for v in product(range(N),repeat=n-1)];L=len(pts);full=(1<<L)-1
    hypers=[sum(1<<k for k,x in enumerate(pts) if (x[j]-x[i])%N==a) for i,j,a in edges]
    fs={full}
    for h in hypers:fs|={x&h for x in fs if x&h}
    F=sorted(fs,key=lambda x:(-x.bit_count(),x));nF=len(F)
    rk=[next(j for j in range(n) if x.bit_count()*N**j==L) for x in F]
    comp={(i,j):F[j]&F[i]==F[j] for i in range(nF) for j in range(i,nF)}
    mu={};budget=Counter();mandatory=0
    for i in range(nF):
        for j in range(i,nF):
            if not comp[i,j]:continue
            val=1 if i==j else -sum(mu[i,k] for k in range(i,j) if (i,k) in mu and comp[k,j])
            mu[i,j]=val;budget[rk[j]]+=abs(val);mandatory+=1
    for j,c in budget.items():ck(c<=2**j*comb(len(edges),j),'exact double-Mobius rank budget')
    weights=[(i*i*13+3*i+2)%19-8 for i in range(L)]
    A=[sum(w for p,w in enumerate(weights) if X>>p&1) for X in F]
    W=[0]*nF
    for p,w in enumerate(weights):
        t=full
        for H in hypers:
            if H>>p&1:t&=H
        W[F.index(t)]+=w
    for i in range(nF):
        ck(W[i]==sum(z*A[j] for (a,j),z in mu.items() if a==i),'signed affine-class inversion')
    # Explicit, independent forest basis extension count using labelled tests.
    forest_count=0;single=0
    def close(S):
        Z=full
        for a in S:Z&=hypers[a]
        return Z
    by={x:i for i,x in enumerate(F)}
    bases=defaultdict(list)
    for k in range(n):
        for S in combinations(range(len(edges)),k):
            X=close(S)
            if X and rk[by[X]]==k:bases[X].append(S)
    seen=set()
    for (i,j),val in mu.items():
        by0=bases[F[i]][0];allowed=[q for q,H in enumerate(hypers) if F[j]&H==F[j] and F[i]&H!=F[i]]
        n_ext=0
        for C in combinations(allowed,rk[j]-rk[i]):
            B=tuple(sorted(by0+C))
            if close(B)==F[j]:
                n_ext+=1; t=(B,by0)
                ck(t not in seen,'injective labelled compatible forest subset coding');seen.add(t)
        ck(abs(val)<=n_ext,'Mobius absolute bound by contracted forest bases')
        forest_count+=n_ext
    for X in F:
        must=[(i,j,a) for (i,j,a),h in zip(edges,hypers) if X&h==X]
        touched={i for i,j,a in must}|{j for i,j,a in must}
        ck(len(touched)<=2*rk[by[X]],'nonisolated positions vs affine rank');single+=1
    return dict(N=N,times=n,potential_edges=len(edges),flats=nF,exact_incidence_intervals=mandatory,
                explicit_injective_forest_codes=forest_count,exact_nonisolated_bounds=single)

def exactposets():
    cases=[(3,4,[(i,j,a) for i,j in combinations(range(4),2) for a in (0,1)]),
           (5,4,[(i,j,0) for i,j in combinations(range(4),2)]+[(0,2,1),(1,3,4),(1,2,2)]),
           (9,4,[(i,j,0) for i,j in combinations(range(4),2)]+[(0,1,3),(1,2,6),(0,3,4)]),
           (5,5,[(0,1,0),(0,1,1),(1,3,0),(1,4,2),(2,3,0),(3,4,1),(0,4,2),(2,4,4)]),
           (3,5,[(i,j,0) for i,j in combinations(range(5),2)])]
    return [poset(*c) for c in cases]

def polymod(v,s):
    a=list(v[:]);den=len(s)-1
    while len(a)>den:
        c=a[-1];k=len(a)-1-den
        for j,x in enumerate(s):a[k+j]-=c*x
        a.pop()
    return a
def polys():
    counts=Counter();sat=Counter()
    for N in (3,5,7,9,11):
        phi=([1,0,0,1,0,0,1] if N==9 else [1]*N)
        for n in range(2,7):
            for it,pat in enumerate(parts(n)):
                k=len(set(pat));ends={pat[0],pat[-1]};fb=sorted(set(pat)-ends);d=len(fb)
                if d>2 or (it+2*n)%4!=0:continue
                shifts=[(i*i+3*i+it)%N for i in range(n)];fix={t:(2*t+1)%N for t in ends}
                def F(y):
                    dy=fix|dict(zip(fb,y));x=[(dy[a]+b)%N for a,b in zip(pat,shifts)]
                    return (-pow(8,-1,N)*sum(3*u*u-2*u*v+3*v*v for u,v in zip(x,x[1:])))%N
                vec=list(product(range(N),repeat=d));table={x:F(x) for x in vec};zz=(0,)*d
                hist=Counter(table.values());oc=[sum(hist[x]*hist[(x-j)%N] for x in range(N)) for j in range(N)]
                ee=[tuple(int(i==j) for j in range(d)) for i in range(d)]
                def add(x,y):return tuple((a+b)%N for a,b in zip(x,y))
                ker=[v for v in vec if all((F(add(v,l))-table[v]-table[l]+table[zz])%N==0 for l in ee)]
                pred=[0]*N
                for v in ker:pred[(F(v)-table[zz])%N]+=N**d
                ck(not any(polymod([a-b for a,b in zip(oc,pred)],phi)),'exact complete graph Gauss square in the cyclotomic field')
                if len(ker)==1:
                    ck(not any(polymod([a-N**d*(j==0) for j,a in enumerate(oc)],phi)),'nondegenerate sharp per-free-coordinate square-root factor')
                    sat[N]+=1
                counts[N]+=1
    return dict(exact_full_Gauss_graphs=dict(counts),sharp_nondegenerate_graphs=dict(sat))

def combinatorial():
    st=Counter();inc=0;mob=0;tails=0
    for r in range(1,9):
        hist=Counter();F=Counter()
        for p in parts(r+1):
            j=len(p)-len(set(p));hist[j]+=abs(mu0(p))
            v=list(Counter(p).values())
            ck(sum(t for t in v if t>1)<=2*j,'pure equality affected positions')
        C=[1]
        for i in range(r+1):C=[(C[j] if j<len(C) else 0)+i*(C[j-1] if j else 0) for j in range(len(C)+1)]
        for j,v in hist.items():ck(C[j]==v,'absolute Mobius weights are unsigned Stirling');mob+=1
        for n in (3,5,11,31):
            x=Q(1,n);beta=Q(r*(r+1),2*n)
            for J in range(r+1):
                # termwise elementary symmetric bound; rigorous full tail algebra is analytic.
                actual=sum(t*x**j for j,t in hist.items() if j>J)
                upper=sum(beta**j/Q(factorial(j)) for j in range(J+1,r+1));ck(actual<=upper,'exact signed collision order tail');tails+=1
    for a,b in product(range(-31,32),repeat=2):
        f=lambda t:max(-2,min(2,t))
        ck(3*(a*f(a)+b*f(b))-(a*f(b)+b*f(a))>=2*(a*f(a)+b*f(b)),'incidence edge monotone contour lower bound');inc+=1
    return dict(signed_Stirling_controls=mob,exact_finite_tail_controls=tails,monotone_incidence_controls=inc)

def native(N,r):
    import mpmath as mp
    mp.mp.dps=160;pi=mp.pi;h=pow(2,-1,N);inv=pow(8,-1,N);tau=mp.mpf('1e-80')
    z=[mp.exp(2j*pi*i/N) for i in range(N)]
    M=mp.matrix([[z[-inv*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)])
    A=mp.zeros(N);rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(N):
        q=mp.mpf(j)/N;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+h)/N);A[j,(j+1)%N]+=a;A[(j+1)%N,j]+=mp.conj(a)
    U=mp.expm(1j*N*tau*A)*M;P=[U**k for k in range(r+1)];S=mp.zeros(N);D=mp.zeros(N);W={};G=mp.zeros(N);nb=0;nr=0
    for x in product(range(N),repeat=r+1):
        a=mp.fprod(U[t,s] for s,t in zip(x,x[1:]));p=normp(x)
        if p not in W:W[p]=mp.zeros(N)
        W[p][x[-1],x[0]]+=a;S[x[-1],x[0]]+=a;nb+=1
        if len(set(x))==r+1:D[x[-1],x[0]]+=a
        if r+1-len(set((xx-(j*j+1))%N for j,xx in enumerate(x)))<=1:G[x[-1],x[0]]+=a
    norm=lambda X:mp.sqrt(sum(abs(a)**2 for a in X));err=norm(S-P[r]);allparts=list(parts(r+1));bot=tuple(range(r+1))
    As={p:sum((W[q] for q in W if refine(p,q)),mp.zeros(N)) for p in allparts}
    corr=mp.zeros(N);pp=0
    for a,b in combinations(range(r+1),2):
        p=list(bot);p[b]=p[a];p=normp(p)
        diag=mp.diag([P[b-a][j,j] for j in range(N)])
        single=P[r-b]*diag*P[a];corr+=single;err=max(err,norm(As[p]-single));pp+=1
    exp=sum((mu0(p)*As[p] for p in allparts),mp.zeros(N))
    err=max(err,norm(exp-D),norm(As[bot]-P[r]))
    high=sum((mu0(p)*As[p] for p in allparts if r+1-len(set(p))>=2),mp.zeros(N))
    err=max(err,norm(D-(P[r]-corr+high)))
    # Independent unrestricted representative-coordinate contraction for one affine shift pattern.
    G2=mp.zeros(N)
    for p in allparts:
        if len(set(p))<r:continue
        for y in product(range(N),repeat=len(set(p))):
            if len(set(y))!=len(y):continue
            x=[(y[p[j]]+j*j+1)%N for j in range(r+1)]
            a=mp.fprod(U[t,s] for s,t in zip(x,x[1:]));G2[x[-1],x[0]]+=a;nr+=1
    err=max(err,norm(G-G2))
    blocks=0
    if N==3 and r==3:
        # Keep each length-three block rank<=1 independently; direct actual six-step signed sum.
        local=sum((W[q] for q in W if r+1-len(set(q))<=1),mp.zeros(N));globalD=mp.zeros(N)
        for x in product(range(N),repeat=2*r+1):
            if any(r+1-len(set(x[a:a+r+1]))>1 for a in (0,r)):continue
            globalD[x[-1],x[0]]+=mp.fprod(U[t,s] for s,t in zip(x,x[1:]));blocks+=1
        err=max(err,norm(local*local-globalD))
    ck(err<mp.mpf('1e-137'),'literal full/restricted/Mobius/block matrix identity')
    return dict(N=N,r=r,tau='1e-80',dps=160,all_actual_paths=nb,actual_gain_rank_at_most_one_paths=nr,pair_masks=pp,
              actual_mobius_partitions=len(allparts),separate_global_block_paths=blocks,max_residual=mp.nstr(err,6))

if __name__=='__main__':print(json.dumps(dict(affine_posets=exactposets(),combinatorial=combinatorial(),bare_independent_Gauss=polys(),native=[native(n,r) for n,r in [(3,1),(3,3),(5,4),(7,3),(9,3),(13,3)]]),indent=2))
