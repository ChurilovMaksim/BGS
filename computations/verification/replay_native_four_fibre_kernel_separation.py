#!/usr/bin/env python3
"""Exact finite checks for the four-fibre factorial kernel obstruction.

Integer phases modulo 8N on all four combs, rational b_* lower bound, and
finite combinatorial checks of neighbour selection and charging. No numerical
eigensolvers or analytic mixing estimates are used or certified by this file.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations_with_replacement
from math import factorial
import json


def plus(u,v):
    return u[0]+v[0],u[1]+v[1]


def minus(u):
    return -u[0],-u[1]


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def st(u):
    return 3*u[0]+2*u[1],4*u[0]+3*u[1]


def W(N,a,key):
    """W_(a/2), not a modular half: key=(xi_q,xi_p,basis index).
    Eigencharacter R_n=(-1)^(xi.n), phases in units 1/(8N).
    """
    k,l=a
    q,p,j=key
    r,s=(q+k)%2,(p+l)%2
    periods,slot=divmod(2*j+p-l,2*N)
    assert slot%2==s
    phase=k*(4*j+2*p-l)+4*N*periods*r
    return (r,s,slot//2),phase%(8*N)


def half(N,q,p):
    # Half-period identification, distinct from W_(xi/2).
    return N*q,-N*p


@lru_cache(None)
def bare(N,key):
    """Phase numerators of sqrt(N) times the bare four-fibre unitary,
    built independently by half-PERIOD conjugation of the literal M_N."""
    q,p,_=key
    z=half(N,q,p)
    (u,v,i),a=W(N,minus(z),key)
    assert u==v==0
    w=(p,q)
    Lw=(3*p-4*q,-2*p+3*q)
    g,h=p-2*q,-p+q
    scalar=N*N*det(w,Lw)+4*N*g*h
    out=[]
    for j in range(N):
        target,b=W(N,z,(0,0,j))
        raw=-8*pow(8,-1,N)*(3*j*j-2*i*j+3*i*i)
        out.append((target,(a+b+scalar+raw)%(8*N)))
    return tuple(out)


def comb():
    products=motions=characters=ordinary=mutations=0
    dims=(3,5,7,9,11)
    units=list(product(range(-2,3),repeat=2))
    for N in dims:
        for key in product(range(2),range(2),range(N)):
            q,p,i=key
            for a in units:
                ak,ap=W(N,a,key)
                # Compare U W_a with W_(S^t a) U on all four blocks.
                left={x:(ap+y)%(8*N) for x,y in bare(N,ak)}
                right={}
                for x,y in bare(N,key):
                    end,b=W(N,st(a),x)
                    right[end]=(y+b)%(8*N)
                assert left==right
                motions+=1
                for b in units:
                    bk,bp=W(N,b,key)
                    final,extra=W(N,a,bk)
                    direct,phase=W(N,plus(a,b),key)
                    assert final==direct
                    assert (extra+bp-phase+det(a,b))%(8*N)==0
                    mutations+=int((extra+bp-phase-det(a,b))%(8*N)!=0)
                    products+=1
                k,l=a
                same,t=W(N,(2*N*l,-2*N*k),key)
                assert same==key
                assert (t+4*N*(k*l-q*k-p*l))%(8*N)==0
                characters+=1
                if q==p==0:
                    out,t=W(N,(2*k,2*l),key)
                    assert out==(0,0,(i-l)%N)
                    raw=8*k*(i-l*pow(2,-1,N))
                    assert (t-raw-4*N*k*l)%(8*N)==0
                    ordinary+=1
    assert mutations>0
    return {"odd_sizes":dims,"products":products,"wrong_sign_rejected":mutations,
            "bare_metaplectic_covariances":motions,"deck_characters":characters,
            "ordinary_vs_modular":ordinary}


def floorq(x):
    return x.numerator//x.denominator


def ceilq(x):
    return -floorq(-x)


def atan_inv(q,n=20):
    a=sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
    b=a+Q((-1)**n,(2*n+1)*q**(2*n+1))
    return min(a,b),max(a,b)


def pi_box():
    a,b=atan_inv(5)
    c,d=atan_inv(239)
    lo,hi=16*a-4*d,16*b-4*c
    p=Q(314159265358979,10**14)
    assert p<lo<hi<p+Q(1,10**14)<Q(22,7)
    return p


def bump_box(x,scale):
    t=1/(1-x*x)
    if t>=16:
        assert Q(5,2)**16>10**6
        return 0,ceilq(Q(scale,10**6))
    v=-t/32
    assert -Q(1,2)<v<0
    lo=sum(v**i/factorial(i) for i in range(12))
    hi=lo+v**12/factorial(12)
    assert 0<lo<hi<=1
    return floorq(scale*lo**32),ceilq(scale*hi**32)


def cosine_box(x,pi,scale):
    z=x-floorq(x+Q(1,2))
    assert abs(z)<=Q(1,2)
    a=2*z*pi
    val=sum((-1)**i*a**(2*i)/factorial(2*i) for i in range(11))
    err=abs(a)**22/factorial(22)+Q(1,10**14)
    return floorq(scale*(val-err)),ceilq(scale*(val+err))


def bstar():
    M=512
    scale=10**12
    grid=(0,2,4,6,8,10,12,14,15)
    assert grid[0]==0 and 16-grid[-1]<=1
    assert max(b-a for a,b in zip(grid,grid[1:]))<=2
    pi=pi_box()
    X=[Q(2*i+1,2*M) for i in range(M)]
    weights=[bump_box(x,scale) for x in X]
    # For h(x)=exp(-t) cos(2*pi*y*x), t=1/(1-x^2), 0<=y<=2,
    # exp(-t)t^r <= r! gives |h''|<=148+2*4*13+13^2<500.
    assert 4*factorial(4)+8*factorial(3)+2*factorial(2)==148
    assert 148+2*4*13+13**2<500
    err=Q(500,24*M*M)
    denom=M*scale**2
    data={}
    for j in grid:
        lo=hi=0
        for x,(a,b) in zip(X,weights):
            c,d=cosine_box(Q(j,8)*x,pi,scale)
            vals=(a*c,a*d,b*c,b*d)
            lo+=min(vals)
            hi+=max(vals)
        data[j]=(Q(lo,denom)-err,Q(hi,denom)+err)
    bot,top=data[0]
    assert 0<bot<top
    scaled={}
    for j,(a,b) in data.items():
        four=(a/bot,a/top,b/bot,b/top)
        assert min(four)>Q(1,80) or max(four)<-Q(1,80)
        scaled[j]=[floorq(10**6*min(four)),ceilq(10**6*max(four))]
    # On a radius 1/1120 around such a node, |F| >= 1/160 by
    # |F'|<=2*pi<7. Its translate back has |F|>=1/2.
    r=Q(1,1120)
    assert Q(1,80)-7*r==Q(1,160) and Q(1,8)+r<Q(1,6)
    lower=2*r*Q(1,8)*Q(1,2*160**2)
    assert lower==Q(1,229376000)
    return {"midpoints_per_node":M,"F_times_10pow6_at_j_over_8":scaled,
            "kappa_lower":str(lower),"each_signed_liminf_lower":str(3*lower/8)}


def charging():
    # Allow all repeated phases on an N-site grid. The shortest arc in
    # cyclic order between two listed labels may have zero length.
    configurations=omitted=0
    for N in (3,5,7,9):
        for X in combinations_with_replacement(range(N),N):
            starts=[i for i in range(N) if
                    X[(i+1)%N]-X[i]+(N if i+1==N else 0)<=2]
            oriented={(i,(i+1)%N) for i in starts}
            assert len(oriented|{(j,i) for i,j in oriented})>=N
            for i in range(N):
                for h in range(2,N-1):
                    j=(i+h)%N
                    gap=X[j]-X[i]+(N if i+h>=N else 0)
                    step=1 if gap<=N-gap else -1
                    size=h if step>0 else N-h
                    # Strongest relevant S for this particular pair.
                    S=min(h,N-h)-1
                    middle=[(i+step*r)%N for r in range(1,size)]
                    assert len(middle)>=S>=1
                    assert all(min(abs(X[k]-X[i]),N-abs(X[k]-X[i]))<=min(gap,N-gap)
                               for k in middle)
                    omitted+=1
            configurations+=1
    return {"configurations":configurations,"omitted_pairs":omitted}


def main():
    report={"cover":comb(),"canonical_bstar":bstar(),"cyclic_order":charging()}
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
