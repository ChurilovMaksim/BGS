#!/usr/bin/env python3
"""Rational, matrix-free two-sided bound for the actual scaled Abel loss.
Large integer windows use no dense spectral data. Uses proof in the two notes.
"""
from fractions import Fraction as Q
from math import gcd
import json
import pinned_abel_replay as b
from pinned_abel_sparse_replay import exact_pi, fast_sine, pell, sparse_history

def literal_variance(n,r):
    R4={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
    R=lambda k:R4.get(k,0)
    marks={}
    for l in (-1,0,1):
        for k in range(-9,10):
            x=(2000*(abs(k)==7)+100*(R(k)-4*(k==0))) if l==0 else -3*R(k)
            y=(-5*(R(k-1)-R(k+1))) if l==0 else -4*l*R(k)
            if x or y:
                u,v=l%n,k%n
                xx,yy=marks.get((u,v),(0,0))
                marks[u,v]=xx+x,yy+y
    orbits={}
    for w,(x,y) in marks.items():
        vv=w
        o=[]
        for _ in range(r):
            o.append(vv)
            a,c=vv
            vv=(3*a+4*c)%n,(2*a+3*c)%n
            if vv==w:
                break
        b.check(vv==w and r%len(o)==0,"Weyl orbit closure")
        key=min(o)
        X,Y,L=orbits.get(key,(0,0,len(o)))
        b.check(L==len(o),"Weyl orbit length")
        orbits[key]=X+x,Y+y,L
    return sum(Q((x*x+y*y)*r,4000**2*L) for x,y,L in orbits.values()) # r tr_N Q^2

def outward_scale(lo,hi,places):
    fac=10**places
    return [lo*fac//b.PREC,-(-hi*fac//b.PREC)]

def full_jet(n,r,q,pi):
    hist=sparse_history(n,r)
    tset={t for _,h in hist for t in h}
    sine={t:fast_sine(n,t,pi) for t in tset}
    _,grad=b.bare_and_slope(n,hist,q,sine)
    return grad

def one(r,pi):
    n=pell(r)
    q=b.alternating(Q(1),lambda j:-Q(2,n)/(j+1),count=110)
    hn=q*(1+q)/(n**3*(1-q)**3)
    v=literal_variance(n,r)
    if r>=17:
        b.check(v==Q(1650797,4000000),"second moment on this finite sample")
    g=max(pell(gcd(r,j)) for j in range(1,r))
    ar=Q(r*g,n)
    # V r^2/N^2 between the rank bounds, subtract the squared first moments.
    lo=b.Box.cast(v*(1-ar)-Q(121*r*r,n*n))
    hi=b.Box.cast(v*(1+ar))
    centered=hn*b.Box(lo.lo,hi.hi)
    # Block Hessian remainder and real third derivative. Uniform first
    # variation used above r=39, exact fibre gradient at the lower end.
    error=b.Box.cast(Q(18*r**5,n**3)+Q(64*n*n*r*r,10**80))
    if r<=39:
        linear= -full_jet(n,r,q,pi)*Q(r*r*10**80,n**5)
    else:
        gl=b.Box.cast(Q(9*r**5*10**80,n**7))
        linear=b.Box(-gl.hi,gl.hi)
    scaled=centered+linear+b.Box(-error.hi,error.hi)
    # Due to small factors, apply the exact rational to the endpoint integers,
    # not a rounded intermediate Box. Absolute display in units of 1e-6.
    physical=[Q(scaled.lo,b.PREC)*Q(n**5,10**160*r*r),
              Q(scaled.hi,b.PREC)*Q(n**5,10**160*r*r)]
    sign='loss' if scaled.lo>0 else 'gain' if scaled.hi<0 else 'unresolved'
    return {'r':r,'N':n,'signed_loss_status':sign,
            'exact_r_trN_Q2':str(v),
            'scaled_loss_interval_units_1e-12':outward_scale(scaled.lo,scaled.hi,12),
            'loss_interval_in_micro_units':[int((physical[0]*10**6).__floor__()),
                                           int((physical[1]*10**6).__ceil__())]}

if __name__=='__main__':
    b.PREC=10**180
    pi=exact_pi()
    rows=[one(r,pi) for r in range(29,98,2)]
    b.check(rows[0]['signed_loss_status']=='gain' and rows[-1]['signed_loss_status']=='unresolved',
            'bracketing controls')
    b.check(all(row['signed_loss_status']=='loss' for row in rows[1:-1]),
            'resolved positive loss window')
    r91=rows[(91-29)//2]['loss_interval_in_micro_units']
    r95=rows[(95-29)//2]['loss_interval_in_micro_units']
    b.check(56656788*10**6<r91[0]<=r91[1]<56663521*10**6,'r91 physical brackets')
    b.check(21762*10**17<r95[0]<=r95[1]<25277*10**17,'r95 physical brackets')
    b.check(Q(pell(95),4*95)-Q(r95[1],10**6)>3*10**33,'r95 remains far from Haar')
    for row in rows:
        print(json.dumps(row))
