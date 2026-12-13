"""Finite exact Pell/CRT lifts and signed block-relocation degree controls."""
from itertools import product
from math import gcd,lcm
from random import Random

def req(cond):
    if not cond: raise ArithmeticError("grid partner replay")
def mul(A,B,M):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%M,(a*f+b*h)%M,(c*e+d*g)%M,(c*f+d*h)%M)
def pw(A,n,M):
    R=(1,0,0,1)
    while n:
        if n&1:R=mul(R,A,M)
        A=mul(A,A,M);n//=2
    return R
L=(3,-4,-2,3)
I=(1,0,0,1)
def av(A,v,M):
    a,b,c,d=A; x,y=v
    return ((a*x+b*y)%M,(c*x+d*y)%M)
def sub(v,w,M):
    return ((v[0]-w[0])%M,(v[1]-w[1])%M)
def add(v,w,M):
    return ((v[0]+w[0])%M,(v[1]+w[1])%M)
def vp(x,p):
    k=0
    while x and x%p==0:x//=p;k+=1
    return k if x else 10**8
def order(p):
    for r in range(1,2*(p+1)):
        if pw(L,r,p)==I:return r
    raise ArithmeticError("prime order")
def adjustment(p,r):
    m=p*p;a=1
    while pw(L,r,m)==I:m*=p;a+=1
    return a
rng=Random(8823)
primes=(3,5,7,11,13,17,19,23,29,31)
orders={p:order(p) for p in primes}
depths={p:adjustment(p,r) for p,r in orders.items()}
tests=0; cycles=0
for inds in [(p,) for p in primes]+[(3,7),(3,5,7),(7,11,13),(3,7,13,19),(5,11,19,23)]:
    for s in range(2,8):
        exponent={p:s if i==0 else max(1,s-i-1) for i,p in enumerate(inds)}
        M=1
        for p in inds:M*=p**exponent[p]
        ds={p:orders[p]*p**max(0,exponent[p]-depths[p]) for p in inds}
        d=lcm(*ds.values())
        for _ in range(10):
            while 1:
                v=(rng.randrange(M),rng.randrange(M))
                if gcd(gcd(*v),M)==1:break
            req(av(pw(L,d,M),v,M)==v)
            for p in primes:
                if d%p==0:req(av(pw(L,d//p,M),v,M)!=v)
            for p in inds:
                if exponent[p]-depths[p]<=max([0]+[vp(orders[l],p) for l in inds if l!=p]):continue
                P=pw(L,d//p,M)
                w=sub(av(P,v,M),v,M)
                req(w!=(0,0) and all(p*x%M==0 for x in w))
                req(av(P,w,M)==w)
                for j in (0,1,d//p//2):
                    z=av(pw(L,j,M),v,M); ww=av(pw(L,j,M),w,M)
                    for i in range(p):
                        req(av(pw(P,i,M),z,M)==add(z,(i*ww[0],i*ww[1]),M))
                    if ww[0]==0:req(av(L,ww,M)[0]!=0)
                    cycles+=1
            tests+=1
# Exact good-index Vandermonde guard for CRT polynomial phases.
coefs=0
for inds in [(3,5),(3,7,11),(7,13),(5,11,19,23)]:
    for s in (10,30,51):
        M=1; Q=1; B=4
        for p in inds:Q*=p**s;M*=p**B
        D=M*lcm(*(orders[p] for p in inds))
        P=pw(L,D,Q)
        for p in inds:
            Qp=p**s
            diag=[(P[i]-(1 if i in (0,3) else 0))%Qp for i in range(4)]
            c=B+depths[p]+vp(lcm(*(orders[q] for q in inds)),p)
            req(all(x%p**c==0 for x in diag))
            th=tuple((x//p**c)%p for x in diag)
            req(th[0]==th[3]==0 and th[1] and th[2])
            for w in product(range(p),repeat=2):
                if w==(0,0): continue
                z=w
                for jj in range(12):
                    t=av(th,z,p)
                    req(z[0] or t[0])
                    z=t
                    coefs+=1
# Explicit relinked masks, each source date used once even with reversals.
relinks=0
for m in range(6,43):
    for _ in range(60):
        k=rng.randrange(1,m//2+1)
        cuts=sorted(rng.sample(range(1,m),k-1))
        blocks=[list(range(a,b)) for a,b in zip([0]+cuts,cuts+[m])]
        moved=blocks[:];rng.shuffle(moved)
        perm=[-1]*m
        for original,rev in zip(moved,[rng.randrange(2) for _ in moved]):
            start=sum(v>=0 for v in perm)
            image=list(range(start,start+len(original)))
            if rev:image.reverse()
            for a,b in zip(original,image):perm[a]=b
        req(sorted(perm)==list(range(m)))
        M=rng.randrange(1,4)
        remain=set(range(m));selected=[]
        while remain:
            x=min(remain);selected.append(x)
            remove={y for y in remain if min((y-x)%m,(x-y)%m)<M or min((perm[y]-perm[x])%m,(perm[x]-perm[y])%m)<M}
            req(len(remove)<=4*M)
            remain-=remove
        req(4*M*len(selected)>=m)
        relinks+=1
print(f"PASS: {tests} mixed-order fixtures, {cycles} exact p-cycles, {coefs} CRT coefficient guards, {relinks} signed relinking masks")
