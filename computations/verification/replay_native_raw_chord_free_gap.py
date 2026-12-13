"""Integral replay for free-gap sewing F1--F9.

Four-letter comparison unitary with sign involution. The seams may be
arbitrary noncommuting Gaussian-integer matrices divided by powers of 5.
All contractions and error checks below use integer arithmetic only.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import permutations, product
from math import prod



D=range(4)
def neg(i):
    return i^2
Q=[[ (4,-2,1,2)[(a-b)%4] for b in D] for a in D]
for a,b in product(D,repeat=2):
    assert Q[neg(a)][neg(b)]==Q[a][b]
    assert sum(Q[c][a]*Q[c][b] for c in D)==25*int(a==b)
P=[[x*x for x in row] for row in Q]
# P/25 is a symmetric circulant with nontrivial eigenvalues .6,.6,.36.
for u,ev in [((1,1,1,1),25),((1,0,-1,0),15),((0,1,0,-1),15),((1,-1,1,-1),9)]:
    assert all(sum(x*y for x,y in zip(row,u))==ev*u[i] for i,row in enumerate(P))


def power(A):
    out=[[[int(i==j) for j in D] for i in D]]
    for _ in range(48):
        out.append([[sum(A[i][k]*out[-1][k][j] for k in D)
                    for j in D] for i in D])
    return out
Qp=power(Q)
Pp=power(P)


def addall(w):
    x=y=0
    for a,b in w:x+=a;y+=b
    return x,y
def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def bar(x):
    return x[0],-x[1]
def mag2(x):
    return x[0]**2+x[1]**2
def times(x,k):
    return x[0]*k,x[1]*k
def chain(w):
    t=(1,0)
    for a in w:t=mul(t,a)
    return t
def adj(A):
    return [[bar(A[j][i]) for j in D] for i in D]
def compose(A,B):
    return [[addall(mul(A[i][k],B[k][j]) for k in D)
             for j in D] for i in D]
def tr(A):
    return addall(A[i][i] for i in D)


def seam(j,d,twist):
    # A power of Q, with an optional noncommuting phase on the left.
    z=((1,0),(0,1),(-1,0),(0,-1))
    ph=[z[(j+1)%4],z[(2*j+3)%4]]
    ph=ph+list(map(bar,ph))
    A=[[times(ph[i] if twist else (1,0),Qp[d][i][k]) for k in D] for i in D]
    assert all(A[neg(i)][neg(k)]==bar(A[i][k]) for i,k in product(D,repeat=2))
    assert compose(A,adj(A))==[[(25**d*int(i==k),0) for k in D] for i in D]
    return A


def one_pair():
    cases=direct=0
    for (a,b),twist in product(product(range(6),repeat=2), (False,True)):
        A=seam(0,a+1,twist)
        B=seam(1,b+1,twist)
        normalized=tr(compose(adj(B),A))
        d=a+b+2
        diff=abs(a-b)
        if not twist:
            assert normalized==(5**(d-diff)*sum(Qp[diff][i][i] for i in D),0)
        for L in range(1,11):
            # Clear denominator 5**(d+2L-2).
            total=addall(times(mul(B[neg(x)][y],A[x][neg(y)]),Pp[L-1][y][x])
                         for x,y in product(D,repeat=2))
            rem=addall((times(total,4),times(normalized,-25**(L-1))))
            assert mag2(rem)*5**(2*L-2)<=(
                   16*5**(d+2*L-2)*3**(L-1))**2
            cases+=1
            if not twist and a+b<=4 and L<=3:
                exact=0
                for digits in product(D,repeat=L+a+b):
                    x=digits[:L]
                    u=x+digits[L:L+b]+tuple(map(neg,x))+digits[L+b:]
                    exact+=prod(Q[u[i]][u[i-1]] for i in range(len(u)))
                    direct+=1
                assert total==(exact,0)
    print("one-pair norm inequalities / explicitly summed words",cases,direct)


def matchings(k):
    p=[None]*k
    def step():
        if None not in p:
            yield tuple(p)
            return
        i=p.index(None)
        for j in range(i+1,k):
            if p[j] is not None:continue
            p[i],p[j]=j,i
            yield from step()
            p[i]=p[j]=None
    yield from step()


def labels(p):
    reps=[i for i,j in enumerate(p) if i<j]
    for vals in product(D,repeat=len(reps)):
        x=[None]*len(p)
        for i,v in zip(reps,vals):
            x[i]=v
            x[p[i]]=neg(v)
        yield tuple(x)


def check_layout(pi,sigma,K,d,twist):
    R=len(pi)
    rho=[None]*R
    for i in range(R):rho[sigma[i]]=sigma[pi[i]]
    Rmat=[compose(adj(K[pi[i]]),K[i]) for i in range(R)]
    unseen=set(range(R))
    result=(1,0)
    while unseen:
        i=min(unseen)
        orbit=[]
        while i in unseen:
            unseen.remove(i)
            unseen.remove(pi[i])
            orbit.append(i)
            i=rho[pi[i]]
        assert i==orbit[0]
        def traceprod(indices):
            A=Rmat[indices[0]]
            for i in indices[1:]:A=compose(Rmat[i],A)
            return tr(A)
        value=traceprod(orbit)
        assert value==traceprod([pi[i] for i in reversed(orbit)])
        if not twist:
            gap=abs(sum(d[i]-d[pi[i]] for i in orbit))
            scale=sum(d[i]+d[pi[i]] for i in orbit)
            assert value==(sum(Qp[gap][i][i] for i in D)*5**(scale-gap),0)
        result=mul(result,value)
    # Independent direct seam product: all start and end values.
    actual=addall(chain(K[i][a[i]][b[i]] for i in range(R))
                  for a in labels(pi) for b in labels(rho))
    assert actual==result
    return 4**R


def multi():
    count=combos=0
    for R in (2,4,6):
        d=[1,2,4,3,1,5][:R]
        for twist in (False,True):
            K=[seam(j,e,twist) for j,e in enumerate(d)]
            if twist:assert compose(K[0],K[1])!=compose(K[1],K[0])
            for serial,sigma in enumerate(permutations(range(R))):
                if R==6 and serial%107:continue
                for pi in matchings(R):
                    combos+=check_layout(pi,sigma,K,d,twist)
                    count+=1
    print("oriented gap layouts / endpoint assignments",count,combos)


one_pair()
multi()
