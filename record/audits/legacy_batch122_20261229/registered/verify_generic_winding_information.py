#!/usr/bin/env python3
"""Exact finite group/decoder/conditional-energy checks; entropy continuity
probability comparisons tested numerically only. No native pressure claimed."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from functools import reduce
from fractions import Fraction as Q
from math import log, gcd
import random

G=list(product(range(4),repeat=2)); O=(0,0); I=((1,0),(0,1))
L=((3,-4),(-2,3)); Li=((3,4),(2,3))
def plus(a,b):return tuple((x+y)%4 for x,y in zip(a,b))
def neg(a):return tuple(-x%4 for x in a)
def gs(xs):return reduce(plus,xs,O)
def za(a,b):return tuple(x+y for x,y in zip(a,b))
def zm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zz(a):return sum(x*x for x in a)
def conj(a):return (a[0],-a[1])
def zprod(xs):return reduce(zm,xs,(1,0))
def zsum(xs):return reduce(za,xs,O)
def char(u,x):return ((1,0),(0,1),(-1,0),(0,-1))[sum(a*b for a,b in zip(u,x))%4]
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powL(n):
    A=L if n>=0 else Li
    B=I
    for _ in range(abs(n)):B=mm(A,B)
    return B
def sm(c,B):return tuple(tuple(c*x for x in row) for row in B)
def mv(B,x):return tuple(sum(a*b for a,b in zip(row,x))%4 for row in B)
def H(p):return -sum(float(x)*log(float(x)) for x in p if x)
def hb(p):return H([p,1-p])
def phase(rng,mag):return ((mag,0),(-mag,0),(0,mag),(0,-mag))[rng.randrange(4)]
def rootsets():
    return [[O],[ (x,0) for x in range(4)],
            [(x,x) for x in range(4)],
            [(x,y) for x in (0,2) for y in range(4)],G,
            [x for x in G if mv(L,x)==x]]
def cv(C,j,y):return tuple(mv(row[j],y) for row in C)
def summaps(a,b):return tuple(plus(x,y) for x,y in zip(a,b))
def fmap(C,x):return tuple(gs(mv(c,y) for c,y in zip(row,x)) for row in C)
def code(u,X):return tuple(sum(a*b for aa,bb in zip(u,x) for a,b in zip(aa,bb))%4 for x in sorted(X))
def pull(C,j,u):return gs(mv(tuple(zip(*row[j])),v) for row,v in zip(C,u))
def fft(f):return {u:zsum(zm(v,conj(char(u,x))) for x,v in f.items()) for u in G}
def fmag(z):return abs(z[0])+abs(z[1]) # pure real or imaginary phase times integer
def members(C,K):
    r=len(C);s=len(K)
    imgs=[{cv(C,j,x) for x in K[j]} for j in range(s)]
    B=[];Pre=[]
    for j in range(s):
        B0={tuple(O for _ in range(r))}
        for k in range(s):
            if k!=j:B0={summaps(a,b) for a,b in product(B0,imgs[k])}
        B.append(B0)
        Pre.append({x for x in K[j] if cv(C,j,x) in B0})
    return B,Pre

def conditional():
    rng=random.Random(517);checks=0;nontrivial=0
    for r,s in ((1,2),(2,3),(2,4)):
        for _ in range(10):
            C=[[sm(rng.choice((0,1,-1,2)),powL(rng.randrange(-4,5))) for j in range(s)] for i in range(r)]
            K=[rng.choice(rootsets()) for j in range(s)]
            fs=[{x:phase(rng,rng.randrange(1,8)) for x in X} for X in K]
            gs2=[{x:phase(rng,rng.randrange(1,8)) for x in X} for X in K]
            fhat=[fft(x) for x in fs];ghat=[fft(x) for x in gs2]
            B,Pre=members(C,K)
            dual=list(product(G,repeat=r))
            for j in range(s):
                buckets={}
                for u in dual:buckets.setdefault(code(u,B[j]),[]).append(u)
                f,g=fs[j],gs2[j];X=K[j]
                for us in buckets.values():
                    u0=pull(C,j,us[0]);ch=lambda x:conj(char(u0,x))
                    def zmean(values):return tuple(Q(v,len(us)) for v in zsum(values))
                    fm=zmean(fhat[j][pull(C,j,u)] for u in us)
                    bal=zmean(zm(fhat[j][pull(C,j,u)],conj(ghat[j][pull(C,j,u)])) for u in us)
                    sym=zmean(zm(fhat[j][pull(C,j,u)],ghat[j][pull(C,j,u)]) for u in us)
                    assert fm==zsum(zm(f[x],ch(x)) for x in Pre[j])
                    assert bal==zsum(zm(zm(f[x],conj(g[y])),ch(plus(x,neg(y)))) for x,y in product(X,repeat=2) if plus(x,neg(y)) in Pre[j])
                    assert sym==zsum(zm(zm(f[x],g[y]),ch(plus(x,y))) for x,y in product(X,repeat=2) if plus(x,y) in Pre[j])
                    checks+=3
                    nontrivial+=len(Pre[j])>1
    assert nontrivial>0
    print(f"Conditional Fourier fibres: {checks} exact rational first/balanced/same-sign moment identities, {nontrivial} nontrivial preimage subgroup contexts.")

def decoder():
    rng=random.Random(1318); checks=normchecks=small=entropychecks=0
    for r,s in ((1,2),(2,2),(1,3),(2,3)):
        for trial in range(20):
            C=[[sm(rng.choice((0,1,-1,2)),powL(rng.randrange(-4,5))) for j in range(s)] for i in range(r)]
            K=[rng.choice(rootsets()) for j in range(s)]
            B,Pre=members(C,K)
            fs=[]
            for j,X in enumerate(K):
                selected=rng.choice(X)
                f={x:phase(rng,(1000 if x==selected else 1) if trial%2 else rng.randrange(1,8)) for x in X}
                fs.append(f)
            Ls=[sum(zz(z) for z in f.values()) for f in fs];den=reduce(lambda a,b:a*b,Ls,1)
            p={x:Q(reduce(lambda a,b:a*b,(zz(f[y]) for f,y in zip(fs,x)),1),den) for x in product(*K)}
            fibres={};raw={}
            for x in p:
                eta=fmap(C,x);fibres.setdefault(eta,[]).append(x)
                raw[eta]=za(raw.get(eta,O),zprod(f[y] for f,y in zip(fs,x)))
            q={eta:sum(p[x] for x in xs) for eta,xs in fibres.items()}
            R0={eta:Q(zz(z),den) for eta,z in raw.items()}
            ker=[x for x in p if fmap(C,x)==tuple(O for _ in range(r))]
            assert all(all(x[j] in Pre[j] for j in range(s)) for x in ker)
            assert all(len(xs)==len(ker) for xs in fibres.values())
            W=[]
            for j,f in enumerate(fs):
                W.append({v:Q(sum(fmag(f[x])*fmag(f[plus(x,v)]) for x in K[j]),Ls[j]) for v in K[j]})
            eps=sum(reduce(lambda a,b:a*b,(W[j][v] for j,v in enumerate(x)),Q(1)) for x in ker if any(v!=O for v in x))
            bound=reduce(lambda a,b:a*b,(sum(W[j][v] for v in Pre[j]) for j in range(s)),Q(1))-1
            assert eps<=bound
            assert sum(abs(R0[eta]-q[eta]) for eta in q)<=eps
            d={eta:max(xs,key=lambda x:p[x]) for eta,xs in fibres.items()}
            err=1-sum(p[x] for x in d.values());assert 2*err<=eps
            total=sum(R0.values())
            assert abs(total-1)<=eps
            checks+=1
            if total==0:assert eps>=1;continue
            R={eta:v/total for eta,v in R0.items()}
            assert sum(abs(R[eta]-q[eta]) for eta in q)<=2*eps
            lifted={d[eta]:v for eta,v in R.items()}
            l1=sum(abs(lifted.get(x,0)-v) for x,v in p.items())
            assert l1<=3*eps
            tv=l1/2
            if len(p)>1:
                assert abs(H(R.values())-H(p.values()))<=hb(tv)+float(tv)*log(len(p)-1)+1e-12
            bad=[x for x in p if abs(lifted.get(x,0)-p[x])>p[x]/2]
            assert sum(p[x] for x in bad)<=2*l1
            assert sum(lifted.get(x,0) for x in bad)<=3*l1
            normchecks+=1;entropychecks+=1
            if eps<Q(1,100):small+=1
    assert small>0
    print(f"Fourier intensity/decoder: {checks} exact fibre/kernel, Hellinger and max-decoder bounds; {normchecks} normalized and relative-information-tail checks; {entropychecks} finite entropy continuity checks ({small} near-lossless instances).")

def physicalcount():
    checked=0
    for s,N,width,T in ((3,18,8,4),(4,15,7,3),(5,8,5,2)):
        signs=[1]*(s-2)+[-1,-1];periods=range(N,N+width)
        pairbad=set()
        for ms in product(periods,repeat=s):
            if sum(a*b for a,b in zip(signs,ms))!=0:continue
            if not any(gcd(ms[j],ms[k])>T for j,k in combinations(range(s),2)):continue
            j,k=next((j,k) for j,k in combinations(range(s),2) if gcd(ms[j],ms[k])>T)
            u=next(i for i in range(s) if i not in (j,k))
            key=(j,k,u,ms[j],ms[k],tuple(ms[i] for i in range(s) if i not in (j,k,u)))
            assert key not in pairbad
            pairbad.add(key);checked+=1
            assert ms[u]==-sum(signs[i]*ms[i] for i in range(s) if i!=u)*signs[u]
    print(f"Signed clock hyperplane: {checked} exact high-gcd-pair reconstruction certificates.")

if __name__=="__main__":
    conditional();decoder();physicalcount()
