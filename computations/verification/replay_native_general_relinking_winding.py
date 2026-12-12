#!/usr/bin/env python3
"""Exact finite arithmetic for connected forward relinkings.
No timing, asymptotic Gibbs, or signed physical estimates are inferred here.
Standard library only. Import-safe; intentionally fail if Python drops assertions.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json
from itertools import permutations, combinations
from functools import lru_cache
from collections import Counter
from math import gcd, isqrt

I=(1,0,0,1)
L=(3,-4,-2,3)
LI=(3,4,2,3)
O=(0,0,0,0)
E=(1,0)
F=(0,1)

def add(A,B):return tuple(x+y for x,y in zip(A,B))
def sub(A,B):return tuple(x-y for x,y in zip(A,B))
def sc(k,A):return tuple(k*x for x in A)
def dv(A,k):
    assert all(x%k==0 for x in A)
    return tuple(x//k for x in A)
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def mv(A,v):
    a,b,c,d=A;x,y=v
    return (a*x+b*y,c*x+d*y)
def det(A):a,b,c,d=A;return a*d-b*c
def adj(A):a,b,c,d=A;return(d,-b,-c,a)
def mod(v,k):return tuple(x%k for x in v)
def cen(v,k):return tuple((x+k//2)%k-k//2 for x in v)
def norm(v):return max(map(abs,v))

@lru_cache(None)
def power(n):
    if n==0:return I
    if n==1:return L
    if n==-1:return LI
    h=power(n//2)
    return mm(mm(h,h),L) if n%2 else mm(h,h)
def ret(n):return sub(power(n),I)



def tsum(ts):
    it=iter(ts)
    z=next(it)
    for term in it:z=add(z,term)
    return z

def bez2(i,j):
    u,v,s,t=I,O,O,I
    while i!=j:
        if i<j:i,j,u,v,s,t=j,i,s,t,u,v
        i-=j
        u,v=sub(u,mm(power(i),s)),sub(v,mm(power(i),t))
    return i,u,v

def bez(exps,shifts,signs):
    g=exps[0]; U=[I]
    for e in exps[1:]:
        g,A,B=bez2(g,e)
        U=[mm(A,x) for x in U]+[B]
    return g,[sc(k,mm(x,power(-t))) for x,t,k in zip(U,shifts,signs)]

def cyclic(seq):
    x=0;z=[]
    for i in seq:z.append(x);x+=i
    return z


Z=(0,0)


def smith_index(blocks):
    cols=[mv(A,e) for A in blocks for e in (E,F)]
    return gcd(*(a*d-b*c for (a,b),(c,d) in combinations(cols,2)))


def normalized(pairs,G):
    # Quotients (L^x-L^y)/(L^G-I), with their Bezout coefficients.
    assert pairs and all(x!=y for x,y in pairs)
    g,W=bez([abs(x-y) for x,y in pairs],
            [min(x,y) for x,y in pairs],
            [1 if x>y else -1 for x,y in pairs])
    assert g==G
    D=ret(G)
    C=[dv(mm(sub(power(x),power(y)),adj(D)),det(D)) for x,y in pairs]
    assert smith_index(C)==1
    return C,W


def dot(A,B):
    return tsum(mm(x,y) for x,y in zip(A,B))


def act(A,v):
    return tsum(mv(x,y) for x,y in zip(A,v))


def build(lengths,order):
    n=len(lengths)
    assert sorted(order)==list(range(n)) and order[-1]==n-1
    t=cyclic(lengths)
    s=[None]*n
    sig=[None]*n
    j=0
    for i,b in enumerate(order):
        s[b]=j
        j+=lengths[b]
        sig[(order[i-1]+1)%n]=b
    assert j==sum(lengths) and sig[0]==order[0]
    T=t[-1]
    assert T==s[-1]
    off=[x-y for x,y in zip(s,t)]
    p=[t[sig[i]]-t[i] for i in range(n)]
    q=[s[sig[i]]-s[i] for i in range(n)]
    assert p==[off[i-1]-off[sig[i]] for i in range(n)]
    assert q==[off[i-1]-off[i] for i in range(n)]
    G=gcd(*off)
    assert G==gcd(*p)==gcd(*q)>0
    anchor={}
    cycles=[]
    for i in range(n):
        if i in anchor:
            continue
        a=i
        cyc=[]
        while i not in anchor:
            anchor[i]=a
            cyc.append(i)
            i=sig[i]
        assert i==a
        cycles.append(cyc)
    idx=[i for i in range(n) if i!=anchor[i]]
    assert len(idx)==n-len(cycles)>=2 and len(idx)%2==0
    for cyc in cycles:
        assert sum(q[i] for i in cyc)==0
    C,U=normalized([(t[i],t[anchor[i]]) for i in idx],G)
    B,V=normalized([(T-s[i],T-s[sig[i]]) for i in idx],G)
    assert dot(U,C)==dot(B,V)==I and dot(B,C)==O
    UV=dot(U,V)
    R=[sub(v,mm(c,UV)) for v,c in zip(V,C)]
    assert dot(U,R)==O and dot(B,R)==I
    m=sum(lengths)
    d=gcd(m,G)
    assert smith_index([ret(m),ret(G)])==-det(ret(d))
    assert tsum(mm(power(m-s[sig[i]]),sub(power(t[sig[i]]),power(t[i])))
                for i in range(n))==O
    return t,s,sig,cycles,idx,G,d,B,C,U


def transport(lengths,order,kit,X,M):
    """Integer-scaled lifted recurrence. Generic fixtures are formal, not
    assertions of small physical errors; the small examples are tested below."""
    n=len(lengths)
    m=sum(lengths)
    t,s,sig,cycles,idx,G,d,B,C,U=kit
    assert mod(mv(ret(m),X),M)==Z
    jump=[cen(mv(sub(power(t[sig[i]]),power(t[i])),X),M) for i in range(n)]
    w=[dv(tsum(jump[i] for i in cyc),M) for cyc in cycles]
    rhs=dv(tsum(mv(power(m-s[sig[i]]),jump[i]) for i in range(n)),M)
    z=dv(sc(M,mv(adj(ret(m)),rhs)),det(ret(m)))
    Y=mod(add(X,z),M)
    assert mod(mv(ret(m),Y),M)==Z
    initial=sub(z,jump[0])
    err=initial
    errsize=norm(err)
    for i in order:
        assert mod(sub(mv(power(s[i]),Y),mv(power(t[i]),X)),M)==mod(err,M)
        for _ in range(lengths[i]):
            err=mv(L,err)
            errsize=max(errsize,norm(err))
        err=sub(err,jump[(i+1)%n])
    assert err==initial
    corr=tsum(mv(power(m-s[cyc[0]]),v) for cyc,v in zip(cycles,w))
    assert mod(mv(adj(ret(d)),sub(rhs,corr)),-det(ret(d)))==Z
    assert mod(rhs,2)==mod(tsum(w),2)
    H=None
    if all(v==Z for v in w):
        v=[None]*n
        for cyc in cycles:
            v[cyc[0]]=Z
            for i,j in zip(cyc,cyc[1:]):
                v[j]=add(v[i],jump[i])
        assert all(sub(v[sig[i]],v[i])==jump[i] for i in range(n))
        v=[v[i] for i in idx]
        base=act(U,v)
        assert mod(sub(base,mv(ret(G),X)),M)==Z
        k=[dv(sub(vv,mv(c,base)),M) for c,vv in zip(C,v)]
        H=dv(act(B,v),M)
        assert act(U,k)==Z and act(B,k)==H
        assert rhs==mv(mm(power(m-t[-1]),ret(G)),H)
        assert (z==Z)==(H==Z)
        if 2*norm(z)<M:
            assert (mod(X,M)==Y)==(H==Z)
    return w,H,Y,errsize,max(map(norm,jump))


def all_orders():
    out=Counter()
    for n in range(3,8):
        for prefix in permutations(range(n-1)):
            if prefix==tuple(range(n-1)):
                continue
            order=prefix+(n-1,)
            out["orders"]+=1
            for lengths in [(1,)*n,tuple(1+(2*i+1)%3 for i in range(n)),
                            tuple(3*(1+(i*i+n)%2) for i in range(n))]:
                out["schedules"]+=1
                kit=build(lengths,order)
                if kit[6]>1:
                    out["larger_finite_index"]+=1
                D=ret(sum(lengths))
                M=-det(D)
                for seed in ((1,1),(3,7),(-11,5),(isqrt(M//7),isqrt(M//13))):
                    X=mod(sc(-1,mv(adj(D),seed)),M)
                    w,H,_,_,_=transport(lengths,order,kit,X,M)
                    out["lifted_fixtures"]+=1
                    if H is not None:
                        out["zero_circulation"]+=1
                    elif mod(tsum(w),2)!=Z:
                        out["charge_change"]+=1
                    else:
                        out["circulation_but_same_color"]+=1
    assert out["orders"]==867 and out["schedules"]==2601
    assert out["lifted_fixtures"]==10404
    assert out["zero_circulation"]==7832 and out["charge_change"]==2537
    assert out["circulation_but_same_color"]==35 and out["larger_finite_index"]==952
    return dict(out)


def rotation():
    lengths=(1,4,2,4)
    order=(2,1,0,3)
    X=(8317,8317)
    M=16238
    w,H,Y,e,r=transport(lengths,order,build(lengths,order),X,M)
    assert H==(99,-70) and all(v==Z for v in w)
    assert Y==(8351,8293)==mod(mv(power(5),X),M)
    assert len({mod(mv(power(j),X),M) for j in range(11)})==11
    assert max(e,r)*128<M
    return {"period":11,"rotation":5,"winding":H,"max_numerator":max(e,r),
            "denominator":M}


def circulation(D):
    j=(D-1)//2
    P=tsum(power(t) for t in range(-j,j+1))
    n=P[0]
    assert n%2==1 and P==sc(n,I)
    A=power(D)
    assert ret(D)==sc(n,mm(power(j),ret(1)))
    assert -det(ret(D))==4*n*n
    assert mod(A,n)==I
    assert all(mod(power(i),n)!=I and -det(ret(i))<n*n for i in range(1,D))
    q=4*n**3
    X=sc(-1,mv(adj(ret(D)),E))
    step=sc(q//n,E)
    assert mv(ret(D),X)==step
    Y=add(sc(2,X),step)
    x,y=mod(X,2*q),mod(Y,2*q)
    peak=0
    # Compare every original target date against the reordered source.
    errors=[mv(power(l),X) for l in range(D)]
    for i in range(n):
        assert mod(x,q)==mod(add(X,sc(i,step)),q)
        assert mod(y,q)==mod(add(Y,sc(2*i,step)),q)
        arc=(1+2*i)%n
        target=mod(add(X,sc(arc,step)),q)
        assert cen(sub(add(X,sc((arc+1)%n,step)),target),q)==step
        for l in range(D):
            if i or l:
                assert mod(x,q)!=mod(X,q) and mod(y,q)!=mod(Y,q)
            err=cen(sub(y,target),q)
            assert err==errors[l]
            peak=max(peak,norm(err))
            x,y=mod(mv(L,x),2*q),mod(mv(L,y),2*q)
            target=mod(mv(L,target),q)
    cX=dv(mod(sub(x,X),2*q),q)
    cY=dv(mod(sub(y,Y),2*q),q)
    assert cX==E and cY==Z and sc(n,step)==sc(q,E)
    assert peak*n<2*q
    return {"arc_length":D,"valence":n,"least_period":n*D,
            "source_color":cX,"shadow_color":cY,
            "max_error_numerator":peak,"denominator":q}


def main():
    result={"arithmetic":all_orders(),"nonzero_rotation":rotation(),
            "large_cycles":[circulation(D) for D in (3,5,7,9,11)]}
    print(json.dumps(result,sort_keys=True,indent=2))


if __name__=="__main__":
    main()
