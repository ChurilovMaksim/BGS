#!/usr/bin/env python3
"""Exact finite checks for the integer hard-wall Fourier envelope and scales."""
from fractions import Fraction as Q


def check(ok,label):
    if not ok:
        raise RuntimeError(label)


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def scale(x,k):
    return x[0]*k,x[1]*k


def put(series,d,value):
    series[d]=add(series.get(d,(Q(0),Q(0))),value)


def cosine(n):
    return {n:(Q(1,2),Q(0)),-n:(Q(1,2),Q(0))} if n else {0:(Q(1),Q(0))}


def sine(n):
    return {n:(Q(0),Q(-1,2)),-n:(Q(0),Q(1,2))}


def convolution(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items():
            put(out,i+j,mul(x,y))
    return out


def root_floor(n,power):
    lo, hi=0,1
    while hi**power<=n:
        hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**power<=n:
            lo=mid
        else:
            hi=mid
    return lo


def main():
    c7={0:(Q(1),Q(0))}
    c1={0:(Q(1),Q(0))}
    for n,z in cosine(7).items():
        put(c7,n,scale(z,-1))
    for n,z in cosine(1).items():
        put(c1,n,z)
    r=convolution(c7,c1)
    rs=convolution(r,sine(1))
    check(rs[7]==(0,0) and rs[-7]==(0,0),"literal horizontal sine cancellation")
    horizontal=cosine(7)
    for n,z in r.items():
        put(horizontal,n,scale(z,Q(1,10)))
    for n,z in rs.items():
        put(horizontal,n,scale(z,Q(1,100)))
    put(horizontal,0,(Q(-1,10),Q(0)))
    check(horizontal[0]==(0,0),"constant coefficient")
    check(horizontal[7]==horizontal[-7]==(Q(9,20),0),"dominant cosine")
    h_expected={1:Q(11,100),2:Q(5,1000),5:Q(25,10000),
                6:Q(55,1000),8:Q(55,1000),9:Q(25,10000)}
    h={n:sum(abs(z) for z in horizontal[n])+sum(abs(z) for z in horizontal[-n])
       for n in horizontal if n>0 and n!=7}
    h={n:x for n,x in h.items() if x}
    check(h==h_expected,"literal horizontal Gaussian rational components")
    phase={1:(Q(-3,10),Q(-4,10)),-1:(Q(-3,10),Q(4,10))}
    v={}
    for q,z in r.items():
        shifted=scale(z,-1 if q%2 else 1)
        for p,a in phase.items():
            mode=scale(mul(shifted,a),Q(1,100))
            exact_abs=abs(z[0])/200
            check(mode[0]**2+mode[1]**2==exact_abs**2,"vertical phase magnitude")
            v[abs(q)]=v.get(abs(q),Q(0))+exact_abs
    v={n:x for n,x in v.items() if x}
    check(v=={0:Q(1,100),1:Q(1,100),6:Q(5,1000),7:Q(1,100),8:Q(5,1000)},
          "shifted vertical magnitude groups")

    def ceiling(n):
        return Q(n,7)**(3 if n<=7 else 4)

    envelope=sum(x*ceiling(n) for n,x in h.items())+sum(x*ceiling(n+1) for n,x in v.items())
    check(envelope==Q(165792,960400) and envelope<Q(174,1000),"normalized remainder")
    check(Q(707,1000)**2<Q(1,2) and Q(9,10)*Q(707,1000)-Q(174,1000)>Q(46,100),
          "dominant derivative margin")
    check(sum(h.values())+sum(v.values())+Q(9,10)<2,"Fourier absolute sum")
    nchecks=0
    for root in (1,2,3,7,10,140,1597):
        for d in (-1,0,1):
            n=root**100+d
            if n>0:
                got=root_floor(n,100)
                check(got==(root-1 if d==-1 else root),"integer power rounding")
                nchecks+=1
    check(4-Q(13,2)*Q(49,100)==Q(163,200),"flat action error power")
    check(3-Q(9,2)*Q(49,100)==Q(159,200),"orientation/density error power")
    check(1-Q(2,100)==Q(196,200),"main power")
    check(Q(2,8)*3*Q(46117,4200000)==Q(46117,5600000),"upper-wall coefficient apart from pi^-2")
    print(f"PASS literal Fourier groups={len(h)+len(v)}; exact envelope=165792/960400<.174; derivative gap>.46")
    print(f"PASS integer hundredth-root boundary cases={nchecks}; exact scale separation and coefficient arithmetic")


if __name__=="__main__":
    main()
