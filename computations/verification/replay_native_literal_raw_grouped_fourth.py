#!/usr/bin/env python3
"""Independent exact Pell and Weyl checks on the two literal raw bands."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
from math import gcd,isqrt
from itertools import product
import json


def pell(j):
    h,v=1,0
    for _ in range(j):
        h,v=h+2*v,h+v
    assert h*h-2*v*v==(-1)**j
    return h,v


def dim(j):
    h,v=pell(j)
    n=h if j%2 else v
    return n//(n&-n)


def rotate(w,j,N):
    x,y=w
    h,v=pell(j)
    a=h*h+2*v*v
    b=2*h*v
    return ((a*x+2*b*y)%N,(b*x+a*y)%N)


def mul(p,q):
    # Fourier product in exact Gaussian integers.
    out=Counter()
    for (a,b),(x,y) in p.items():
        for (c,d),(u,v) in q.items():
            w=a+c,b+d
            A,B=out.get(w,(0,0))
            out[w]=A+x*u-y*v,B+x*v+y*u
    return out


def symbol():
    # 2(1-cos7q) and 2(1+cos q), times additive box
    # 100 + 10 sin(q) + 10 cos(p-alpha), alpha from (-3+4i)/5.
    r4=mul({(0,0):(2,0),(0,7):(-1,0),(0,-7):(-1,0)},
           {(0,0):(2,0),(0,1):(1,0),(0,-1):(1,0)})
    raw=mul(r4,{(0,0):(100,0),(0,1):(0,-5),(0,-1):(0,5),
                (1,0):(-3,-4),(-1,0):(-3,4)})
    assert raw.pop((0,0))==(400,0)
    for k in (-7,7):
        a,b=raw[(0,k)]
        raw[(0,k)]=(a+2000,b)
    out={k:v for k,v in raw.items() if v!=(0,0)}
    assert len(out)==32
    assert sum(abs(a)+abs(b) for a,b in out.values())==4744
    for (x,y),(a,b) in out.items():
        assert out[-x,-y]==(a,-b)
    return out


def egorov(N):
    # Exact entries, multiplied by 8 before reducing; M T = T' M.
    def M8(x,y):
        return -(3*x*x-2*x*y+3*y*y)
    tests=0
    for (a,b),x,y in product(symbol(),(0,1,-1,N//2,N-1),(0,1,-1,N//2,N-1)):
        c,d=rotate((a,b),1,N)
        lhs=M8(x,y-a)+4*b*(2*y-a)
        rhs=M8(x+c,y)+4*d*(2*x+c)
        assert not (lhs-rhs)%N
        tests+=1
    return tests


def peak(N,R):
    assert N%2 and not N%7
    assert rotate((1,0),R,N)==(1,0) and rotate((0,1),R,N)==(0,1)
    g=[]
    for j in range(1,R):
        a,b=rotate((1,0),j,N)
        d=gcd(N,a-1,b)
        assert d==gcd(N,dim(gcd(R,j)))
        assert d<N
        g.append(d)
    return max(g)


def canonical(w,N,R):
    # Group by S action; no assumption on smaller orbit lengths.
    first=(w[0]%N,w[1]%N)
    rep=first
    a,b=first
    for d in range(1,R+1):
        a,b=(3*a+4*b)%N,(2*a+3*b)%N
        if (a,b)==first:
            assert R%d==0
            return rep,d
        if (a,b)<rep:
            rep=a,b
    raise AssertionError


def grouped(N,R):
    # Combined Q Weyl orbits, then square aggregated over S-orbits of output labels.
    rows={}
    for w,(x,y) in symbol().items():
        rep,d=canonical(w,N,R)
        assert d==R and rep!=(0,0)
        a,b=rows.get(rep,(0,0))
        rows[rep]=a+x,b+y
    assert len(rows)==30
    v=Q(sum(x*x+y*y for x,y in rows.values()),4000**2*R)
    assert v==Q(1650797,4000000*R)
    # Round up each post-collision magnitude at denominator 4000*10^8.
    den=10**8
    masses={w:isqrt((x*x+y*y)*den*den)+1 for w,(x,y) in rows.items()}
    class_sum=Counter()
    for (x,y),c in masses.items():
        for (a,b),q in masses.items():
            for _ in range(R):
                tag=canonical(((x+a)%N,(y+b)%N),N,R)
                class_sum[tag]+=c*q
                a,b=(3*a+4*b)%N,(2*a+3*b)%N
    assert sum(class_sum.values())==R*sum(masses.values())**2
    numerator=sum(t*t*(R//d) for (rep,d),t in class_sum.items())
    fourth=Q(numerator,(4000*den)**4*R**3)
    assert fourth>=v*v
    return v,fourth,len(class_sum)


def check(R):
    N=dim(R)
    g=peak(N,R)
    tests=egorov(N)
    v,tr4,size=grouped(N,R)
    beta=Q(N*N,10**80)
    theta=beta/N
    L=Q(593,500)
    D=R*L*L*theta*theta*2*N+2*R*L*theta
    assert 2*beta*L<9
    # e < 11/4 by the factorial-series tail after degree 3.
    assert 1+1+Q(1,2)+Q(1,6)+Q(1,24)*Q(5,4)<Q(11,4)
    gamma=Q(g,N)*Q(11,4)**9
    err=2*R*D+R*gamma**2+Q(R,N)*(2*L*beta+1)
    c2=beta*beta*v
    lo=1-Q(7,3)*c2+Q(31,15)*c2**2-Q(254,315)*c2**3-err
    hi=1-Q(7,3)*c2+Q(31,120)*beta**4*(2*tr4+6*v*v)+err
    assert err<Q(1,10**20) and lo<hi
    if R==105:
        assert N==7769927470067109254612252866121474934193
        assert lo>Q(9966616,10**7) and hi<Q(9966638,10**7)
        assert tr4<Q(46162395646,10**15) and size==46415
        assert g==12477253282759
        assert 1-2*c2-D>Q(997,1000)
    else:
        assert R==108 and N==19327204043555040941574116445308350591185
        assert lo>Q(8813410,10**7) and hi<Q(8843841,10**7)
        assert tr4<Q(43638251679,10**15) and size==47780
        assert g==82663163018885960315
        assert 1-2*c2-D>Q(893,1000)
    assert gamma+D<Q(4,10**17)
    return {"R":R,"N":N,"peak":g,"egorov_tests":tests,"sum_orbits":size,
            "fourth":float(tr4),"lower":float(lo),"upper":float(hi),
            "off_res_upper":float(gamma+D),"err":float(err)}


if __name__=="__main__":
    print(json.dumps([check(R) for R in (105,108)],sort_keys=True,indent=2))
