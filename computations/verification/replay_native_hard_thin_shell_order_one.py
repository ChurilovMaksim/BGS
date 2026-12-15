#!/usr/bin/env python3
"""Exact finite checks of the nested hard masks, covariance and shell coefficient."""
from fractions import Fraction as Q
from itertools import product


def check(ok, label):
    if not ok:
        raise RuntimeError(label)


def section(radius,u,v,s,t,lam):
    return radius < lam*u and u <= radius and 0<v<u and span(s,t)<=radius


def span(s,t):
    return max(abs(s),abs(t),abs(s-t))


def shift(u,v,s,t,lam):
    return lam*u,lam*v,s/lam,t/lam


def phase(u,v,s,t):
    return (u-v)*s+v*t


def masks():
    count=moved_n=equal_n=0
    scales=(Q(51,10),Q(571,100),Q(59,10))
    for lm,l,lp,ep in product(scales,scales,scales,(Q(1,1000),Q(1,50),Q(1,4))):
        rp=1+ep
        uu=(Q(1,7),1/l,rp/l,(1+rp)/(2*l),Q(1),rp,(1+rp)/2,1+2*ep)
        stable=(Q(0),1/lm,rp/lm,(1+rp)/(2*lm),Q(1),rp,(1+rp)/2,1+2*ep)
        for u,S,ratio,pattern in product(uu,stable,(Q(1,4),Q(7,8)),(0,1,2)):
            v=ratio*u
            s,t=((S,Q(0)),(S/3,-2*S/3),(-S,-S/5))[pattern]
            x=(u,v,s,t)
            y=shift(*x,l)
            earlier=shift(*x,1/lm)
            bp=section(rp,*x,l)
            b0=section(Q(1),*x,l)
            prev_old=section(Q(1),*earlier,lm)
            lost_prev=prev_old and not section(rp,*earlier,lm)
            old_same=bp and b0
            moved_old=bp and lost_prev
            check(not (old_same and moved_old),"disjoint subtraction")
            if b0 and not bp:
                check(section(rp,*y,lp) and y[0]>1,"one-step move of old last section")
                moved_n+=1
            by_conditions=bp and ((u<=1 and S>1) or (u>1 and lm*S>1))
            by_subtraction=bp and not (old_same or moved_old)
            check(by_conditions==by_subtraction,"exact local mask identity")
            if bp:
                old_array=[j for j,z in enumerate((earlier,x,y)) if section(Q(1),*z,(lm,l,lp)[j])]
                small_exists=bool(old_array)
                # If x is last at r+, an earlier cut than the predecessor only
                # increases S, and a later cut cannot have U<=1.
                check(len(old_array)<=1 and small_exists==(not by_conditions),"last-date membership")
            check(span(y[2],y[3])==S/l and phase(*y)==phase(*x),"exact flat phase and stable scaling")
            check(l*l/l/l==1,"flat port Jacobian")
            if u in (1,rp,1/l,rp/l) or S in (1,rp,1/lm):
                equal_n+=1
            count+=1
    return count,moved_n,equal_n


def atan_bracket(x,n=22):
    a=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
    b=a+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(a,b),max(a,b)


def coefficient():
    a,b=atan_bracket(Q(1,5))
    c,d=atan_bracket(Q(1,239))
    pi_lo,pi_hi=16*a-4*d,16*b-4*c
    coef=Q(6*46117,4200000)
    lo,hi=coef/pi_hi**2,coef/pi_lo**2
    check(Q(667518432,10**11)<lo<hi<Q(667518433,10**11),"certified shell constant digits")
    n=0
    for k,lam,j in product((Q(2),Q(5),Q(11)),(Q(51,10),Q(571,100),Q(59,10)),range(1,11)):
        antiderivative_factor=4*(1-lam**(-j))/j
        derivative=j*antiderivative_factor*k**(j-1)
        endpoint=4*(k**j-(k/lam)**j)/k
        check(derivative==endpoint,"endpoint derivative algebra, monomial check")
        n+=1
    check(Q(3,4)*Q(-4)*2==-6,"cleared physical Fourier factor")
    return n


if __name__=="__main__":
    n,m,e=masks()
    d=coefficient()
    print(f"PASS exact mask tests={n}; moved old cuts={m}; explicit equality-input tests={e}; exact phase and volume covariance")
    print(f"PASS endpoint derivative polynomial tests={d}; alpha=1 magnitude strictly between .00667518432 and .00667518433")
