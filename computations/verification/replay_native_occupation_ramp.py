#!/usr/bin/env python3
"""Independent rooted permutation, Gaussian-integer and literal plateau-sector checks."""
from itertools import permutations,product,combinations
from math import comb,factorial,prod
from collections import Counter,defaultdict
import random,json

def ck(p,t):
    if not p:raise ArithmeticError(t)
def edge(a,b):return tuple(sorted((a,b)))
def E(p):return {edge(p[j],p[j-1]) for j in range(len(p))}
def setup(pi):
    m=len(pi);one=E(tuple(range(m)));two=E(pi);exc=one^two;common=one&two
    near=[{i} for i in range(m)]
    for i,j in one|two:near[i].add(j);near[j].add(i)
    return m,len(exc)//2,exc,common,near
def matching(g,avoid=()):
    m,d,exc,common,near=g;free={e for e in exc if not set(e).intersection(avoid)};match=[]
    while free:
        e=min(free);match.append(e);delete=near[e[0]]|near[e[1]];free={x for x in free if not set(x).intersection(delete)}
    touch={j for e in match for j in e};nu=len(match)
    ck(32*nu>=2*d-4*len(avoid),'greedy independent mismatch lower count')
    ck(not any(v in touch for v in avoid),'selected vertices exterior for the repeated label')
    ca=sum(1 for i,j in common if i not in touch and j not in touch)
    sa=sum(1 for i,j in exc if i not in touch and j not in touch)
    ck(2*ca+sa+7*nu==2*m and -5*nu-sa+2*(m-2*nu-ca)==-2*nu,'seven incident factor and final power')
    return nu

def graphs():
    checks=0;avoidable=0;wmax=0;counts={}
    for m in range(4,10):
        hist=Counter()
        for rest in permutations(range(1,m)):
            if rest[0]>=rest[-1]:continue
            pp=(0,)+rest;g=setup(pp);d=g[1];hist[d]+=1
            if d:
                wmax=max(wmax,matching(g));checks+=1
                for a,b in ([(0,m-1),(1,3)] if m>=7 else list(combinations(range(m),2))):
                    matching(g,(a,b));avoidable+=1
        ck(hist[0]==1 and all(n<=comb(m,d)*factorial(d)*2**d for d,n in hist.items()),'unrooted cycle arrangement count')
        counts[m]=dict(hist)
    rng=random.Random(43719)
    for m in (35,67,103,179):
        for v in range(35):
            pp=list(range(m));rng.shuffle(pp);g=setup(pp)
            wmax=max(wmax,matching(g));checks+=1
            for b in (1,11,26):matching(g,(0,b));avoidable+=1
    return dict(prescribed_unconstrained_geometries=checks,prescribed_single_repeat_geometries=avoidable,largest_extracted_induced_matching=wmax,unrooted_counts=counts)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a):return(a[0],-a[1])
def scale(a,c):return(a[0]*c,a[1]*c)
def mag2(a):return a[0]*a[0]+a[1]*a[1]
def exact_words(n,m,seed):
    U=[[((3*i+2*j+seed+i*j)%5-2,(i+2*j*j+3*seed)%5-2) for j in range(n)] for i in range(n)]
    aa={};oc={};T=defaultdict(lambda:(0,0));nt={}
    for x in product(range(n),repeat=m):
        A=(1,0)
        for i in range(m):A=mul(A,U[x[(i+1)%m]][x[i]])
        oo=tuple(x.count(i) for i in range(n));aa[x]=A;oc[x]=oo;T[oo]=add(T[oo],A);nt[x]=sum(a*(a-1)//2 for a in oo)
    L=sum(mag2(v) for v in T.values());G=sum(prod(factorial(i) for i in o)*mag2(v) for o,v in T.items())
    S=sum(mag2(v) for o,v in T.items() if max(o)<=1);R=sum(sum(a*(a-1)//2 for a in o)*prod(factorial(i) for i in o)*mag2(v) for o,v in T.items())
    G2=(0,0);R2=(0,0)
    for rest in permutations(range(1,m)):
        p=(0,)+rest
        for x,v in aa.items():
            val=mul(v,cj(aa[tuple(x[i] for i in p)]));G2=add(G2,val);R2=add(R2,scale(val,nt[x]))
    ck(scale(G2,m)==(G,0) and scale(R2,m)==(R,0) and S<=L<=G<=R+S,'exact once-counted/Wick/repeat positive squeeze')
    return dict(N=n,m=m,seed=seed,distinct=S,once=L,Wick=G,repeat_envelope=R)

def bilinear():
    cases=0
    for N in (3,5,7,9,13,35,49,105):
        for c in (pow(4,-1,N),-pow(4,-1,N)):
            for a,b in ((0,0),(1,2),(-2,5),(N-1,N-2),(N//3,N//5)):
                hist=Counter((c*i*j+a*i+b*j)%N for i,j in product(range(N),repeat=2))
                # Character orthogonality on j forces c*i+b=0; comparing numerically
                # is unnecessary: all residual nonzero frequency rows are complete roots.
                roots={i for i in range(N) if (c*i+b)%N==0}
                ck(roots=={(-b*pow(c,-1,N))%N},'unit mixed Hessian unique resonance on an odd grid')
                # independent cyclotomic evaluation with exact division by Phi_N.
                polys={1:[-1,1],3:[1,1,1],5:[1]*5,7:[1]*7,9:[1,0,0,1,0,0,1],13:[1]*13}
                def cyclo(n):
                    if n in polys:return polys[n]
                    a=[-1]+[0]*(n-1)+[1]
                    for divisor in range(1,n):
                        if n%divisor==0:
                            B=cyclo(divisor);q=[0]*(len(a)-len(B)+1);bb=list(a)
                            for t in range(len(q)-1,-1,-1):
                                q[t]=bb[t+len(B)-1]
                                for j,x in enumerate(B):bb[t+j]-=q[t]*x
                            ck(all(v==0 for v in bb),'exact cyclotomic divisor');a=q
                    polys[n]=a;return a
                A=[hist[k]-N*int(k==(a*next(iter(roots)))%N) for k in range(N)];P=cyclo(N)
                for k in range(N-len(P),-1,-1):
                    coeff=A[k+len(P)-1]
                    for j,v in enumerate(P):A[k+j]-=coeff*v
                ck(not any(A),'exact two-variable saddle Gauss phase and magnitude');cases+=1
    return cases

def native(n,m):
    import mpmath as mp
    mp.mp.dps=160;pi=mp.pi;tau=mp.mpf('1e-80');h=pow(2,-1,n);inv=pow(8,-1,n)
    z=[mp.exp(2j*pi*i/n) for i in range(n)]
    M=mp.matrix([[z[-inv*(3*x*x-2*x*y+3*y*y)%n]/mp.sqrt(n) for y in range(n)] for x in range(n)]);A=mp.zeros(n)
    rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(n):
        q=mp.mpf(j)/n;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+h)/n);A[j,(j+1)%n]+=a;A[(j+1)%n,j]+=mp.conj(a)
    U=mp.expm(1j*n*tau*A)*M;T=defaultdict(lambda:mp.mpc(0));D={};B={}
    for x in product(range(n),repeat=m):
        v=mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m));o=tuple(x.count(i) for i in range(n));T[o]+=v;D[x]=v;B[x]=sum(a*(a-1)//2 for a in o)
    L=sum(abs(v)**2 for v in T.values());G=sum(prod(factorial(i) for i in o)*abs(v)**2 for o,v in T.items())
    R=sum(prod(factorial(i) for i in o)*sum(a*(a-1)//2 for a in o)*abs(v)**2 for o,v in T.items());S=sum(abs(v)**2 for o,v in T.items() if max(o)<=1)
    G2=0;R2=0;ctr=0;rot={};P=mp.matrix([[abs(U[i,j])**2 for j in range(n)] for i in range(n)])
    H=mp.matrix([[U[i,j]*mp.conj(U[j,i]) for j in range(n)] for i in range(n)])
    for rest in permutations(range(1,m)):
        perm=(0,)+rest;sg=0;sr=0
        for x,v in D.items():
            v0=v*mp.conj(D[tuple(x[i] for i in perm)]);sg+=v0;sr+=v0*B[x]
        G2+=m*sg;R2+=m*sr;ctr+=1
        if perm==tuple(range(m)):rot['forward']=sg
        if perm==(0,)+tuple(range(m-1,0,-1)):rot['reverse']=sg
    PP=P**m;HH=H**m;er=max(abs(G-G2),abs(R-R2),abs(rot['forward']-sum(PP[i,i] for i in range(n))),abs(rot['reverse']-sum(HH[i,i] for i in range(n))))
    ck(er<mp.mpf('1e-133') and S<=L+mp.mpf('1e-140') and L<=G+mp.mpf('1e-140') and G<=R+S+mp.mpf('1e-138'),'native true rooted occupation/Markov/reverse and squeeze')
    # One exclusive-edge signed saddle with all exterior labels fixed.
    perm=(0,2,1,3);u0,v0=0,1;ext=(0,n//2)
    def val(i,j):
        x=[i,j,*ext];return mp.fprod(U[x[(a+1)%4],x[a]] for a in range(4))*mp.conj(mp.fprod(U[x[perm[(a+1)%4]],x[perm[a]]] for a in range(4)))
    common=U[ext[1],ext[0]]
    # edge (2,3) is exclusive in the reference cycle and external, leaving 7 incident factors
    sm=sum(val(i,j) for i,j in product(range(n),repeat=2))/common
    native_saddle=n**mp.mpf('2.5')*abs(sm)
    ck(abs(native_saddle-1)<mp.mpf('1e-68'),'literal near-bare signed two-site saddle normalization at small finite N')
    return dict(N=n,m=m,tau='1e-80',dps=160,all_position_histories=len(D),root_reduced_permutations=ctr,L_over_m=mp.nstr(L/m,8),
                simple_over_m=mp.nstr(S/m,8),Wick_over_m=mp.nstr(G/m,8),repeat_envelope_over_m=mp.nstr(R/m,8),
                scaled_local_saddle_error=mp.nstr(abs(native_saddle-1),5),max_identity_residual=mp.nstr(er,5))
if __name__=='__main__':print(json.dumps(dict(geometry=graphs(), exact_bilinear_grids=bilinear(),
        exact_sector=[exact_words(n,m,s) for n,m in [(2,4),(3,4),(3,5),(4,4)] for s in range(3)],
        native=[native(n,m) for n,m in [(3,4),(5,5),(7,4),(9,4),(13,4)]]),indent=2))
