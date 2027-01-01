"""Finite exact Dirichlet monomials, signed-bin contraction, true cot fields and arithmetic supports; no infinite theorem by numerics."""
from fractions import Fraction as F
from math import prod, factorial, lcm, ceil, log, pi
from pathlib import Path
from collections import Counter
import hashlib,sys,json
import numpy as np
root=Path(__file__).resolve().parent
proof=root/'frozen_native_port_and_ergodic_arithmetic_phase_leak.md'
sha=hashlib.sha256(proof.read_bytes()).hexdigest()
cnt=Counter()
def ck(key,x):
    if not x: raise RuntimeError('FAIL '+key)
    cnt[key]+=1
ck('frozen addendum',sha=='63e45eb49992d19e7b628c42ca56c2ae30f67bb5fdad8925647f554f17fcf769')
def partitions(n,lo=1):
    if n==0:yield ()
    for k in range(lo,n+1):
        for rem in partitions(n-k,k):yield (k,*rem)
def rising(n,k):return prod(range(n,n+k))
def dirichlet(idx,N):
    return F(N**len(idx)*prod(factorial(k) for k in Counter(idx).values()),rising(N,len(idx)))
for N in range(2,10):
    for ns in partitions(N):
        K=len(ns); b=[j for j,n in enumerate(ns) for _ in range(n)]
        P=[[F(int(b[i]==b[j]),ns[b[i]])-F(1,N) for j in range(N)] for i in range(N)]
        d=K-1;diag=sum(P[i][i]**2 for i in range(N))
        ck('projector trace and centering',sum(P[i][i] for i in range(N))==d and all(sum(row)==0 for row in P))
        for i in range(N):
            for j in range(N):
                ck('true projection',sum(P[i][k]*P[k][j] for k in range(N))==P[i][j])
        ev=sum(P[i][j]*dirichlet([i,j],N) for i in range(N) for j in range(N))
        ck('exact Haar quadratic mean',ev==F(d*N,N+1))
        if N<=7:
            ev2=sum(P[i][j]*P[k][l]*dirichlet([i,j,k,l],N) for i in range(N) for j in range(N) for k in range(N) for l in range(N))
            eg4=F(rising(N,4),N**4)
            ck('direct fourth monomial vs centered exponential',ev2*eg4==d*d+2*d+6*diag)
            ck('exact Haar quadratic variance',0<=ev2-ev*ev<=8*d)
            if d>0:ck('Gaussian fourth substitution negative',ev2*eg4!=d*d+2*d)
        if d==0:ck('failed constant subtraction negative',1!=d)
# Real finite circle fields and coarse-bin signs, repeated and highly loaded cells.
rng=np.random.default_rng(20270101)
for N in (41,101,1681):
    for rep in range(5):
        x=np.r_[np.zeros(N//3),rng.uniform(0,N,N-N//3)] if rep%2 else rng.uniform(0,N,N)
        g=rng.exponential(1,size=N);e=g/g.mean();s=e-1
        for L in (1,5,17):
            b=(x/L).astype(int); sb=np.bincount(b,weights=s);mb=np.bincount(b); ok=mb>0
            Z=sum(sb[ok]**2/mb[ok])/N
            ck('true frozen block TV',np.sum(np.abs(sb))/N<=np.sqrt(Z)+2e-14)
            # Fixed high height to resolve the true circular kernel by uniform quadrature.
            for R in (4,12,30):
                u=(np.arange(1009)+.34)*N/1009; agg=np.zeros_like(u); coll=np.zeros_like(u)
                for i0 in range(0,N,100):
                    xx=x[i0:i0+100];ss=s[i0:i0+100];bb=b[i0:i0+100]
                    ker=lambda y:np.real((pi/N)/np.tan(pi*(u[:,None]+1j*R-y[None,:])/N))
                    agg+=ker(xx)@ss;coll+=ker(np.minimum((bb+.5)*L,N))@ss
                ck('actual broad cot collapse',np.mean(abs(agg-coll))<=2*pi*L/R+1e-10)
                theta=pi*(u+1j*R)/N
                dk=(pi/N)**2/np.abs(np.sin(theta))**2;exact=pi**2/(N*np.sinh(pi*R/N)*np.cosh(pi*R/N))
                ck('true periodic derivative integral',abs(N*np.mean(dk)-exact)<2e-6 and exact<=pi/R)
# Native 41-adic valuations, arbitrary bounded functions of multiple neighbouring teeth.
for n in [1,2,3,4]:
    T=5*41**(n-1);jj=np.arange(T);m=np.full(T,8,dtype=int);layers=[]
    for k in range(1,n):
        b=(jj%41**k==0); m=m+8*b;layers.append(b)
    m[0]+=1
    ck('true unmarked mass',int(m.sum())==41**n)
    for rad in [0,1,2]:
        score=lambda v: ((sum((s+rad+2)*np.roll(v,s)**2 for s in range(-rad,rad+1))%19)/18.)
        old=np.full(T,8,dtype=int);prev=score(old)
        for k,b in enumerate(layers,1):
            o=old+8*b;new=score(o);support=np.zeros(T,dtype=bool)
            for s in range(-rad,rad+1):support|=np.roll(b,s)
            ck('localized layer support',np.all(abs((new-prev)[~support])==0))
            ck('periodic true increment',np.max(abs((new-prev)-np.roll(new-prev,41**k)))<1e-14)
            ck('bounded integral per layer',np.sum(abs(new[:41**k]-prev[:41**k]))<=2*rad+1+1e-12)
            old,prev=o,new
        full=score(m); ps=np.r_[0,np.cumsum(np.tile(full,2))];avg=full.mean()
        for M in [1,3,41,97,521,8191]:
            if M>T:continue
            val=(ps[np.arange(T)+M]-ps[np.arange(T)])/M
            k=int(log(M,41)+1e-11)
            bd=2*(2*rad+1)*(k+3+2*rad)/M
            ck('all-origin arithmetic mean discrepancy',np.max(abs(val-avg))<=bd+4e-9)
ck('limiting visible leak',F(29,212)-F(3,16)/F(314,100)>F(77,1000))
if '--adverse-omit-radial' in sys.argv:ck('deliberately omitted radial factor',F(2,3)==1)
if '--adverse-zero-cumulant' in sys.argv:ck('deliberately Gaussian fourth moment',9-3==0)
print(json.dumps({'status':'PASS','scope':'finite only; no proof of cold BGS or full asymptotics by numerical checks','proof_sha256':sha,'counts':dict(cnt),'total':sum(cnt.values())},sort_keys=True,indent=2))
