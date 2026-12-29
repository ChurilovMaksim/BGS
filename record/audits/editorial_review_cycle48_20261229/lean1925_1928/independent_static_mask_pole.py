#!/usr/bin/env python3
"""Exact finite rational and Q(i) controls; independent of Lean and of native numerics."""
from fractions import Fraction as F
from itertools import product
import random, sys
rng=random.Random(19251928)
count=0
def ck(ok, name):
    global count
    if not ok: raise ArithmeticError(name)
    count+=1
def R():return F(rng.randrange(-5,6),rng.randrange(1,7))
def C():return (R(),R())
Z=(F(0),F(0)); O=(F(1),F(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def sq(a):return a[0]**2+a[1]**2
def scale(a,p):return a[0]*p,a[1]*p
def csum(xs):
    r=Z
    for x in xs:r=add(r,x)
    return r
def prod(xs):
    r=O
    for x in xs:r=mul(r,x)
    return r
def M(n):return [[C() for _ in range(n)] for _ in range(n)]
def ma(a,b):return [[add(x,y) for x,y in zip(r,s)] for r,s in zip(a,b)]
def mm(a,b):
    n=len(a)
    return [[csum(mul(a[i][k],b[k][j]) for k in range(n)) for j in range(n)]for i in range(n)]
def ident(n):return [[O if i==j else Z for j in range(n)] for i in range(n)]
def trace(a):return csum(a[i][i] for i in range(len(a)))
def matprod(xs,n):
    r=ident(n)
    for a in xs:r=mm(r,a)
    return r
def normsq(v):return sum(sq(z) for z in v)
def inner(v,w):return csum(mul(conj(x),y) for x,y in zip(v,w))
def vsum(v):return [csum(x) for x in zip(*v)]
def mask(a,p):return [[z if p[i][j] else Z for j,z in enumerate(r)]for i,r in enumerate(a)]
def run():
    for _ in range(120):
        n=rng.randrange(1,5); u,v,x=[C() for _ in range(n)],[C() for _ in range(n)],[C() for _ in range(n)]
        ck(csum(mul(mul(a,conj(b)),c) for a,b,c in zip(u,v,x))==csum(mul(conj(b),mul(a,c)) for a,b,c in zip(u,v,x)),'endpoint associativity')
        bound=max(map(sq,u))
        ck(sum(sq(mul(a,b)) for a,b in zip(u,x))<=bound*normsq(x),'endpoint slice bound')
        # Orthogonal fibers have disjoint supports before the transfer.
        w=[[C() if j//2==i else Z for j in range(2*n)]for i in range(n)]
        a=[[scale(z,F(i+1,n+1)) for z in r]for i,r in enumerate(w)]
        ck(all(inner(w[i],w[j])==Z and inner(a[i],a[j])==Z for i in range(n) for j in range(n) if i!=j),'orthogonal fibers')
        ck(normsq(vsum(w))==sum(map(normsq,w)) and normsq(vsum(a))==sum(map(normsq,a)),'actual orthogonal energy')
        ck(normsq(vsum(a))<=normsq(vsum(w)),'actual orthogonal transfer')
        A,B=M(n),M(n); p=[[bool(rng.getrandbits(1)) for _ in range(n)] for _ in range(n)]
        q=[[bool(rng.getrandbits(1)) for _ in range(n)] for _ in range(n)]
        X,Y=mask(A,p),mask(A,[[not z for z in row]for row in p])
        ck(ma(X,Y)==A,'complete mask resolution')
        L=mm(X,mask(B,q))
        for i in range(n):
            for j in range(n):
                ck(L[i][j]==csum(mul(A[i][k],B[k][j]) for k in range(n) if p[i][k] and q[k][j]),'intersection product')
        f,g=[C() for _ in range(n)],[C() for _ in range(n)]
        F_A=[[mul(f[i],A[i][j]) for j in range(n)] for i in range(n)]
        G_B=[[mul(g[i],B[i][j]) for j in range(n)] for i in range(n)]
        ck(trace(F_A)==csum(mul(f[i],A[i][i]) for i in range(n)),'destination mark')
        ck(trace(mm(F_A,G_B))==csum(prod([f[i],g[j],A[i][j],B[j][i]]) for i in range(n) for j in range(n)),'adjacent mark')
        z,w=C(),C(); flags=list(zip([bool(rng.getrandbits(1)) for _ in range(n)],[bool(rng.getrandbits(1)) for _ in range(n)]));p=[C() for _ in range(n)]
        lhs=csum(mul(t,sub(mul(z if a else O,w if b else O),O)) for t,(a,b) in zip(p,flags))
        a_mass=csum(t for t,(a,b) in zip(p,flags) if a);b_mass=csum(t for t,(a,b) in zip(p,flags) if b)
        both=csum(t for t,(a,b) in zip(p,flags) if a and b)
        ck(lhs==csum([mul(sub(z,O),a_mass),mul(sub(w,O),b_mass),prod([sub(z,O),sub(w,O),both])]),'rare mark inclusion-exclusion')
        t=C()
        ck(mul(t,conj(t))==(sq(t),F(0)),'conjugate Wick weight')
        p=[abs(R()) for _ in range(n)]; f=[R() for _ in range(n)]
        d=max(z*z for z in f)
        ck(sum(x*y*y for x,y in zip(p,f))<=d*sum(p),'rare indicator weighted square')
    # Actual noncommuting matrix words; not merely binomial scalars.
    for _ in range(32):
        B,Cm=M(2),M(2)
        for n in range(6):
            words=[matprod([B if b else Cm for b in bs],2) for bs in product((False,True),repeat=n)]
            S=[[Z,Z],[Z,Z]]
            for a in words:S=ma(S,a)
            ck(S==matprod([ma(Cm,B)]*n,2),'complete noncommuting bit expansion')
            delta=abs(R())
            for bs in product((False,True),repeat=n):
                val=F(1)
                for b in bs:val*=delta if b else 1+delta
                ck(val==delta**sum(bs)*(1+delta)**(n-sum(bs)) and val>=0,'bit count budget')
    for j in range(1,25):
        for n in range(1,12):
            e=F(j,100)
            ck((1+2*e)**n-(1+e)**n<=n*e*(1+2*e)**(n-1),'complement window excess')
    # Exact scalar inverses and norm-bound on coupled resolvent shift.
    for _ in range(400):
        a,b=R() or F(1),R() or F(1);x,y=1/a,1/b
        c,e=R(),R()
        ck(x-y==x*(b-a)*y,'inverse change identity')
        m=max(abs(x),abs(y));ck(abs(c*(x-y)*e)<=abs(c)*m*abs(b-a)*m*abs(e),'coupled inverse')
        a,q,s,a1,q1=R(),R(),R(),R(),R()
        shift=(a1+q1)-(a+q)
        ck(shift==(a1-a)+(q1-q),'pole shift accounting')
        ck(abs(shift-s)<=abs((a1-a)-s)+abs(q1-q),'pole perturbation')
        eps=F(rng.randrange(0,20),20);u=1-eps/2;n=rng.randrange(0,30)
        ck(1-n*eps<=u**n,'near-one power')
    # Real part of normalized complex vector inner product: rational unit-circle parametrization.
    for i in range(-24,25):
        t=F(i,17); q=(F(1)-t*t,2*t);q=scale(q,1/(1+t*t))
        ck(sq(q)==1 and 1-q[0]==sq(sub(q,O))/2,'unit vector real loss')
def negative(which):
    if which=='wrong-mask':
        A=[[O]];ck(mm(mask(A,[[True]]),mask(A,[[False]]))==A,'false union instead of mask intersection')
    elif which=='nonorthogonal':
        w=[[O],[O]];ck(normsq(vsum(w))==sum(map(normsq,w)),'missing fiber orthogonality')
    elif which=='scalar-word':
        A=[[(F(0),F(0)),O],[Z,Z]];B=[[Z,Z],[O,Z]]
        ck(mm(A,B)==mm(B,A),'false scalar commuting word')
    elif which=='rare-overlap':
        z,w=(F(2),F(0)),(F(3),F(0));ck(sub(mul(z,w),O)==add(sub(z,O),sub(w,O)),'missing joint indicator term')
    else:raise RuntimeError('unknown negative')
if __name__=='__main__':
    if len(sys.argv)>1:negative(sys.argv[1]);raise RuntimeError('negative was not rejected')
    run()
    for name in ('wrong-mask','nonorthogonal','scalar-word','rare-overlap'):
        try:negative(name)
        except ArithmeticError:count+=1
        else:raise RuntimeError(name+' failed to reject')
    print('PASS',count,'exact independent Q(i)/rational controls including four negative controls; scoped finite constituent identities only.')
