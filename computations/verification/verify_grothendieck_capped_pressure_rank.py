#!/usr/bin/env python3
"""Exact finite kernels for the capped hard-monitor pressure-rank proof.

Only rational Hilbert-space, stopping-word and exterior-power fixtures are
tested. The external analytic/native semiclassical input is NOT a finite test.
The tiny native interval 1/2 < alpha < 1/D2 is not numerically resolved.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def eye(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))

def diag(values):
    return tuple(tuple(F(v) if i == j else F(0) for j in range(len(values)))
                 for i,v in enumerate(values))

def trans(a):
    return tuple(zip(*a))

def mul(a,b):
    bcols = trans(b)
    return tuple(tuple(sum((x*y for x,y in zip(row,col)), F(0)) for col in bcols)
                 for row in a)

def add(a,b):
    return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))

def scale(v,a):
    return tuple(tuple(F(v)*x for x in r) for r in a)

def sub(a,b):
    return add(a,scale(-1,b))

def tr(a):
    return sum((a[j][j] for j in range(len(a))), F(0))

def hs2(a):
    return sum((x*x for row in a for x in row), F(0))

def power(a,n):
    if n < 0:
        return power(trans(a),-n)  # used only on orthogonal inputs
    b = eye(len(a))
    while n:
        if n & 1:
            b = mul(b,a)
        n //= 2
        if n:
            a = mul(a,a)
    return b

def col(a,j):
    return tuple((r[j],) for r in a)

def columns(a,ix):
    return tuple(tuple(r[j] for j in ix) for r in a)

def givens(n,i,j,c,s):
    assert c*c+s*s == 1
    a = [list(r) for r in eye(n)]
    a[i][i] = a[j][j] = c
    a[i][j],a[j][i] = -s,s
    return tuple(map(tuple,a))

def cyc(n):
    return tuple(tuple(F(i == ((j+1) % n)) for j in range(n)) for i in range(n))

def rowsum(mats,ncols=None):
    if not mats:
        return scale(0,ncols)
    out = scale(0,mats[0])
    for a in mats:
        out = add(out,a)
    return out

def outer(g):
    return mul(g,trans(g))

def first_exit(q,p,x,h,frames,threshold):
    n,d,m = len(q), len(x[0]), 2*h
    assert mul(trans(q),q) == eye(n) and p == trans(p) and mul(p,p) == p
    assert mul(trans(x),x) == eye(d) and mul(p,x) == x
    assert rowsum([scale(w,outer(g)) for w,g in frames]) == eye(n)
    vlist = [x]; defects = []
    for k in range(1,m+1):
        ray=mul(q,vlist[-1])
        cut=mul(p,ray)
        defects.append(mul(power(q,h-k),sub(ray,cut)))
        vlist.append(cut)
    y=mul(power(q,h),x)
    lost=F(d)-hs2(vlist[-1])
    assert lost == sum(map(hs2,defects),F(0)) >= 0
    for j in range(m+1):
        assert y == add(mul(power(q,h-j),vlist[j]),rowsum(defects[:j],x))
    v=b=escaped_mass=defect_weight=F(0)
    classes=[[] for _ in range(m+1)]; survivor=[]
    for w,g in frames:
        assert hs2(g) == 1
        obs=[hs2(mul(p,mul(power(q,j-h),g))) for j in range(m+1)]
        if min(obs)>threshold:
            survivor.append(scale(w,outer(g))); v+=w
            continue
        j=next(s for s,e in enumerate(obs) if e<=threshold)
        classes[j].append(scale(w,outer(g)))
        projected=mul(trans(vlist[j]),mul(power(q,j-h),g))
        assert hs2(projected)<=obs[j]
        b+=w*obs[j]
        measured=hs2(mul(trans(y),g)); escaped_mass+=w*measured
        partial=[mul(trans(a),g) for a in defects[:j]]
        common=rowsum(partial,projected)
        assert mul(trans(y),g)==add(projected,common)
        assert hs2(common)<=j*sum(map(hs2,partial),F(0))
        assert measured<=2*obs[j]+2*j*sum(map(hs2,partial),F(0))
        defect_weight+=w*sum(map(hs2,partial),F(0))
    effects=[rowsum(l,q) for l in classes]
    sandwich=F(0)
    for k,delta in enumerate(defects,1):
        tail=rowsum(effects[k:],q)
        other=rowsum(survivor+effects[:k],q)
        assert add(tail,other)==eye(n)  # both sums of nonnegative frame effects
        val=tr(mul(trans(delta),mul(tail,delta)))
        assert 0<=val<=hs2(delta)
        sandwich+=val
    assert sandwich==defect_weight<=lost
    assert escaped_mass<=2*b+2*m*lost
    assert d<=v+escaped_mass and d<=v+2*b+2*m*lost
    return (any(classes), bool(survivor), lost>0,
            sum(bool(l) for l in classes), b==0 and escaped_mass>0)

def exit_suite():
    n=4
    i=eye(n)
    g1=givens(n,0,2,F(3,5),F(4,5))
    g2=givens(n,1,3,F(5,13),F(12,13))
    g3=givens(n,0,1,F(7,25),F(24,25))
    p=diag((1,1,1,0))
    xb=(columns(i,(0,)),columns(i,(0,1)),columns(g3,(0,2)))
    frames=[(F(1,2),col(t,j)) for t in (i,mul(g2,mul(g1,g3))) for j in range(n)]
    tasks=0; mixed=0; nonzero=0; multi=0; zero_projected_nonzero_escape=0
    for q in (i,cyc(n),mul(cyc(n),g2),mul(g2,mul(cyc(n),g1))):
        for x,h,threshold in product(xb,(0,1,2,3),(F(0),F(1,20),F(2,5))):
            a,c,l,k,z=first_exit(q,p,x,h,frames,threshold)
            tasks+=1; mixed+=a and c; nonzero+=l
            multi+=k>=2; zero_projected_nonzero_escape+=z
    assert tasks==144 and mixed>0 and nonzero>0 and multi>0
    assert zero_projected_nonzero_escape>0
    print(f"first-exit: {tasks} exact fixtures; mixed partitions {mixed}; positive loss {nonzero}; multiple escape dates {multi}; zero projected but positive escaped mass {zero_projected_nonzero_escape}")

def sign_blocks(h,threshold):
    # Multipliers 2,4, weights 1/4,1/8: un-tilted one-step mass 3/8,
    # tilted one-step mass 1. Costs are exact rationals, not native data.
    al=(2,4); w=(F(1,4),F(1,8)); z=sum(w)
    assert sum(a*b for a,b in zip(al,w))==1
    cap=F(0); early=[F(0)]*h
    for n in range(h+1):
        for word in product(range(2),repeat=n):
            ex=prod(al[i] for i in word); wt=prod((w[i] for i in word),start=F(1))
            if ex>threshold:
                continue
            if n==h:
                cap+=wt
            elif ex*max(al)>threshold:
                early[n]+=wt
    assert cap<=z**h
    assert all(t<=F(max(al),threshold) for t in early)
    return cap,sum(early,F(0)),z**h+h*F(max(al),threshold)

def stop_suite():
    blocks=[sign_blocks(h,2**k) for h,k in product(range(8),range(1,8))]
    pairs=0; heterogeneous=0
    for (a,e,up),(b,f,vp) in product(blocks,repeat=2):
        actual=a*b+a*f+e*b+e*f
        assert actual==(a+e)*(b+f)<=up*vp
        pairs+=1; heterogeneous+=bool((a*f or e*b) and up!=vp)
    assert pairs==3136 and heterogeneous>0
    print(f"capped/stopped toy Gibbs words: {len(blocks)} one-sided and {pairs} ordered two-sided fixtures; {heterogeneous} unequal cases with a mixed term")

def compound2(a):
    ij=list(combinations(range(len(a)),2))
    return tuple(tuple(a[i][k]*a[j][l]-a[i][l]*a[j][k] for k,l in ij) for i,j in ij)

def ext_suite():
    # A true rational orthogonal dilation of the nonnormal weighted shift.
    c=(F(1),F(3,5),F(5,13)); s=(F(0),F(4,5),F(12,13))
    n=3; u=cyc(n); b=mul(u,diag(c)); f=mul(u,diag(s))
    q=tuple(tuple(b[i])+tuple(-x for x in f[i]) for i in range(n))+tuple(
        tuple(f[i])+tuple(b[i]) for i in range(n))
    assert mul(trans(q),q)==eye(2*n)
    p=diag((1,1,1,0,0,0)); cut=mul(p,mul(q,p))
    assert tuple(tuple(row[:n]) for row in cut[:n])==b
    assert mul(b,trans(b))!=mul(trans(b),b)
    def svsq(a):
        gram=mul(trans(a),a)
        assert gram==diag(tuple(gram[j][j] for j in range(n)))
        return sorted([gram[i][i] for i in range(n)],reverse=True)
    ct=0
    for n0,t in product(range(1,6),range(25)):
        t0=power(b,n0); bt=power(b,t)
        assert compound2(bt)==power(compound2(b),t)
        assert compound2(mul(bt,t0))==mul(compound2(bt),compound2(t0))
        u2=svsq(t0)[1]  # bound on all but rank one in a single block
        ss=svsq(bt)
        cc=compound2(bt); gg=mul(trans(cc),cc)
        assert gg==diag(tuple(gg[j][j] for j in range(n)))
        assert max(gg[j][j] for j in range(n))==ss[0]*ss[1]
        assert ss[1]**2<=ss[0]*ss[1]<=u2**(t//n0)
        ct+=1
    print(f"exterior-power: {ct} nonnormal compressed-shift powers, exact compound products and long-tail inequalities")

def controls():
    # Universal clock-free defect control fails: misses mass >1/2 at zero
    # free projected weight while total cut energy is at most 4/m.
    for m in (8,16,32,64):
        c,s=F(m*m-1,m*m+1),F(2*m,m*m+1)
        q=givens(2,0,1,c,s); p=diag((1,0))
        x,e2=col(eye(2),0),col(eye(2),1)
        y=mul(power(q,m//2),x); g=mul(power(q,-m//2),e2)
        assert hs2(mul(p,mul(power(q,m//2),g)))==0
        escaped=hs2(mul(trans(y),g)); loss=1-c**(2*m)
        assert escaped>F(1,2) and 0<loss<=F(4,m)
        assert escaped/loss>F(m,8)
    # Large finite-power singular value does not force any nonzero eigenvalue.
    nil=((F(0),F(1)),(F(0),F(0)))
    assert mul(nil,nil)==scale(0,eye(2)) and mul(trans(nil),nil)==diag((0,1))
    # Tested rational model illustrating only strict inequalities, NOT the
    # native D2 gap; equality no longer leaves a strictly positive margin.
    d=F(199,100); alpha=(F(1,2)+1/d)/2; mu=(1-alpha*d)/4
    assert F(1,2)<alpha<1/d and 0<mu<F(1,4)
    assert F(1,2)-mu>alpha*d/2 and 1-(1/d)*d==0
    print("negative/boundary controls: four sharp clock-factor fixtures; nilpotent singular/eigenvalue split; strict cap-margin/end-point distinction")

if __name__=="__main__":
    exit_suite(); stop_suite(); ext_suite(); controls()
    print("PASS (finite fixtures only; native geometric, analytic and pressure inputs are external)")
