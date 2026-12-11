#!/usr/bin/env python3
"""Independent finite signed selectors, all even/odd cumulant refinements, literal paths."""
from collections import defaultdict, Counter
from itertools import product
from math import comb,factorial,prod
from fractions import Fraction as Q
import json
Z=(0,0);ONE=(1,0)
def ck(v,s):
    if not v:raise ArithmeticError(s)
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def times(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def bar(a):return a[0],-a[1]
def scale(a,n):return a[0]*n,a[1]*n
def square(a):return a[0]**2+a[1]**2
def sumg(a):
    s=Z
    for v in a:s=plus(s,v)
    return s
def prodg(a):
    s=ONE
    for v in a:s=times(s,v)
    return s
def parts(n):
    if not n:yield ();return
    for p in parts(n-1):
        for j in range(len(set(p))+1):yield p+(j,)
def kappa(m,J):
    moment={(i,j):int(abs(i-j) not in J) for i in range(m+1) for j in range(m+1)};K={}
    for d in range(1,2*m+1):
        for a in range(m+1):
            b=d-a
            if not 0<=b<=m:continue
            if a: K[a,b]=moment[a,b]-sum(comb(a-1,i)*comb(b,j)*K[i+1,j]*moment[a-1-i,b-j] for i in range(a) for j in range(b+1) if (i+1,j)!=(a,b))
            else: K[a,b]=moment[a,b]-sum(comb(b-1,j-1)*K[0,j]*moment[0,b-j] for j in range(1,b))
    return K
def ref(a,b):
    n=a+b;odd=n%2;ways=Counter()
    for sp,sn,f in ([(0,0,1)] if odd==0 else [(1,0,a),(0,1,b)]):
        if not f:continue
        A=a-sp;B=b-sn
        for c in range(min(A,B)+1):
            if (A-c)%2 or (B-c)%2:continue
            p=(A-c)//2;q=(B-c)//2
            ways[p,q,sp,sn]+=f*factorial(A)*factorial(B)//(2**(p+q)*factorial(p)*factorial(q)*factorial(c))
    den=prod(range(1,n+odd,2));ck(sum(ways.values())==den,'all pair/one-attachment refinements')
    return ways,den
def exact(N,m,seed,J):
    H=[[((i*i+3*j+seed+2*i*j)%5-2,(i+2*j*j+3*seed)%5-2) for j in range(N)] for i in range(N)]
    A={};T=defaultdict(lambda:Z)
    for x in product(range(N),repeat=m):
        y=prodg(H[x[(i+1)%m]][x[i]] for i in range(m));A[x]=y;o=tuple(x.count(i) for i in range(N));T[o]=plus(T[o],y)
    L=sum(square(z) for z in T.values());G=sum(prod(factorial(i) for i in o)*square(z) for o,z in T.items())
    selector=sumg(times(x,bar(y)) for o,x in T.items() for v,y in T.items() if all(abs(a-b) not in J for a,b in zip(o,v)))
    K=kappa(m,J);result=defaultdict(lambda:Z);ns=no=nr=na=fq=0
    for p in parts(2*m):
        C=Counter(p)
        if min(C.values())==1:continue
        ns+=1;no+=int(any(i%2 for i in C.values()));dist=Counter({(0,0,0,0):1});den=1;k0=1
        for j in C:
            a=p[:m].count(j);b=C[j]-a;v,d=ref(a,b);dd=Counter();den*=d;k0*=K[a,b]
            for u,mu in dist.items():
                for w,nu in v.items():dd[tuple(c+k for c,k in zip(u,w))]+=mu*nu
            dist=dd
        nr+=den
        if not k0:continue
        val=Z
        for y in product(range(N),repeat=len(C)):
            x=tuple(y[j] for j in p);val=plus(val,times(A[x[:m]],bar(A[x[m:]])));na+=1
        for (hp,hn,sp,sn),mu in dist.items():
            ck((sp+sn)%2==0 and 2*hp+sp==2*hn+sn,'correct deleted positions on both signs')
            s=(sp+sn)//2;a=hp+hn;t=m-s-len(C);q2=max(a,2*s+2*t)
            ck(t>=0 and m-a-s>=0 and (a+s+t==0 or q2>=2) and 6*a+18*s+12*t<=15*q2,'nonbase half-integer and entropy')
            fq+=int(q2%2);key=a,s,t;result[key]=plus(result[key],scale(val,Q(k0*mu,den)))
    ck(sumg(result.values())==selector and result[0,0,0]==(G,0),'signed law from exact distributed cumulants; zero base is Wick not once-counted')
    return dict(N=N,m=m,J=J,seed=seed,eligible_partitions=ns,including_odd_blocks=no,all_pair_singleton_refinements=nr,explicit_nonzero_label_assignments=na,half_integer_cases=fq,once=L,Wick=G,unscaled_nonzero_selected_sum=selector[0]-L)
def rankchecks():
    c=0
    for a in range(28):
        for s in range(16):
            for t in range(16):
                for wp in range(min(a,2*s+2*t)+1):
                    q=max(a,2*s+2*t);ck(a+2*s+2*t-wp>=q and 6*a+18*s+12*t<=15*q,'combined rank and cut-count');c+=1
    return c
def literal_U(N,mp):
    tau=mp.mpf('1e-80');iv=pow(8,-1,N);hv=pow(2,-1,N);zz=[mp.exp(2j*mp.pi*i/N) for i in range(N)]
    M=mp.matrix([[zz[-iv*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)]);A=mp.zeros(N)
    rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(N):
        q=mp.mpf(j)/N;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+hv)/N);A[j,(j+1)%N]+=a;A[(j+1)%N,j]+=mp.conj(a)
    return mp.expm(1j*N*tau*A)*M
def native(N,m,J):
    import mpmath as mp
    mp.mp.dps=130;U=literal_U(N,mp);T=defaultdict(lambda:mp.mpc(0))
    for x in product(range(N),repeat=m):
        o=tuple(x.count(i) for i in range(N));T[o]+=mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m))
    L=sum(abs(z)**2 for z in T.values());D=sum(z*mp.conj(w) for o,z in T.items() for v,w in T.items() if all(abs(i-j) not in J for i,j in zip(o,v)))
    K=m+max(J)+1;roots=[mp.exp(2j*mp.pi*j/K) for j in range(K)];weights=[int(j==0)-sum(2*mp.cos(2*mp.pi*j*l/K)/K for l in J) for j in range(K)]
    err=max(abs(sum(weights[j]*roots[(j*k)%K] for j in range(K))-int(abs(k) not in J)) for k in range(-m,m+1));avg=0;cnt=0
    for g in product(range(K),repeat=N):
        P=(mp.diag([roots[j] for j in g])*U)**m;avg+=mp.fprod(weights[k] for k in g)*abs(sum(P[j,j] for j in range(N)))**2;cnt+=1
    err=max(err,abs(D-avg));ck(err<mp.mpf('1e-105'),'literal power with independent signed quadrature')
    return dict(N=N,m=m,J=J,dps=130,tau='1e-80',position_words=N**m,signed_diagonals=cnt,smallest_weight=mp.nstr(min(weights),7),selected_nonzero_sum=mp.nstr((D-L).real,12),max_identity_error=mp.nstr(err,6))
if __name__=='__main__':print(json.dumps(dict(exact=[exact(n,m,s,J) for n,m,s,J in [(2,3,1,(1,)),(3,3,1,(1,)),(3,4,1,(1,)),(3,4,2,(1,2)),(2,5,1,(1,))]],rank_checks=rankchecks(),native=[native(3,4,(1,)),native(3,5,(1,2)),native(5,3,(1,))]),indent=2))
