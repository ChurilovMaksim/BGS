#!/usr/bin/env python3
"""Independent fibre enumeration and sparse, matrix-free literal Pell replay.

The large-dimensional route never materializes the Weyl grid or a quantum
matrix. Squared fibre multiplicity is justified by the Smith-factor lemma;
finite comparisons with exhaustive grid enumeration are separate checks.
Use together with pinned_abel_replay.py.
"""
from collections import Counter
from fractions import Fraction as Q
from math import gcd
import argparse
import json
import mpmath as mp
import pinned_abel_replay as base

def matrix_product(a,b):
    x,y,z,t=a
    u,v,w,k=b
    return (x*u+y*w,x*v+y*k,z*u+t*w,z*v+t*k)

I=(1,0,0,1)
S=(3,4,2,3)

def sparse_history(n,cap):
    cc=base.coeff_real_4000(n)
    out=[]
    B=I
    half=pow(2,-1,n)
    for _ in range(cap):
        B=tuple(x%n for x in matrix_product(S,B))
        d=(1-B[0],-B[1],-B[2],1-B[3])
        g=gcd(n,*d)
        size=g*g
        red=n//g
        a,b,c,e=(x//g for x in d)
        det=a*e-b*c
        base.check(gcd(det,red)==1, "reduced determinant not invertible")
        iv=pow(det,-1,red)
        hh=Counter()
        for (u,v),coeff in cc.items():
            if coeff==0 or u%g or v%g:
                continue
            U,V=u//g,v//g
            x,y=((e*U-b*V)*iv)%red, ((a*V-c*U)*iv)%red
            base.check((d[0]*x+d[1]*y-u)%n==0 and (d[2]*x+d[3]*y-v)%n==0, "preimage")
            t=(half*(u*y-v*x))%n
            hh[t]+=coeff*size
        out.append((size,hh))
        if B==I:
            return out
    raise ArithmeticError("period exceeds declared cap")

def smith_ratio(matrix):
    a,b,c,d=matrix
    g=gcd(a,b,c,d)
    return abs(a*d-b*c)//(g*g)

def finite_general_smith():
    cats=((3,4,2,3),(2,1,1,1),(3,2,1,1),(-2,-1,-1,-1),(4,3,1,1))
    markset=[(k,l) for k in range(-9,10) for l in (-1,0,1) if k or l]
    base.check(sum(abs(i)*gcd(a if a==0 else 1,min(b,4001-b))**2 for (a,b),i in base.coeff_real_4000(4001).items())==196896, "literal coefficient mass")
    fibre_tests=0
    for cat in cats:
        x,y,z,t=cat
        base.check(x*t-y*z==1 and abs(x+t)>2,"hyperbolic unimodular")
        ratios={1:smith_ratio((x-1,y,z,t-1)),0:smith_ratio((x-t,2*y,2*z,t-x))}
        B=I
        for m in range(1,13):
            B=matrix_product(cat,B)
            D=(1-B[0],-B[1],-B[2],1-B[3])
            base.check(smith_ratio(D)==ratios[m%2],"Smith ratio factor")
            for n in (3,5,7,9,15,21,35):
                a,b,c,d=D
                count=Counter(((a*u+b*v)%n,(c*u+d*v)%n) for u in range(n) for v in range(n))
                size=count[0,0]
                g=gcd(n,a,b,c,d)
                base.check(all(z==size for z in count.values()),"unequal affine fibres")
                base.check(size<=ratios[m%2]*g*g,"Smith kernel bound")
                if cat==S:
                    base.check(size==g*g, "literal Smith equality")
                for u,v in markset:
                    fibre=count[u%n,v%n]
                    if fibre:
                        base.check(fibre<=ratios[m%2]*gcd(u,v)**2,"fixed-label bound")
                    fibre_tests+=1
    matches=0
    for n in range(3,36,2):
        a,b=sparse_history(n,n**3+1),base.history(n)
        base.check(a==b,"integer sparse and enumerated histories disagree")
        matches+=len(a)
    return {'integer_fixed_label_tests':fibre_tests,'sparse_exhaustive_histograms':matches,
            'hyperbolic_generators':len(cats),'literal_C':'12306/125'}

def exact_pi():
    def at(x):
        return base.alternating(x,lambda k: -x*x*(2*k+1)/(2*k+3), count=125)
    return 16*at(Q(1,5))-4*at(Q(1,239))

def fast_sine(n,t,pi):
    a=2*t
    sign=1
    if a>n:
        sign=-1
        a=2*n-a
    a=min(a,n-a)
    base.check(0<=2*a<n, "sine quadrant")
    arg=pi*a/n
    term=arg
    x2=arg*arg
    total=base.Box.cast(0)
    for k in range(84):
        total=total+term
        term= -term*x2/((2*k+2)*(2*k+3))
    nxt=total+term
    return sign*base.Box(min(total.lo,nxt.lo),max(total.hi,nxt.hi))

def pell(k):
    h,v=1,0
    for _ in range(k):
        h,v=h+2*v,h+v
    return h

def pell_row(k,pi):
    n=pell(k)
    hist=sparse_history(n,k)
    tset={t for _,h in hist for t in h}
    sine={t:fast_sine(n,t,pi) for t in tset}
    q=base.alternating(Q(1),lambda j:-Q(2,n)/(j+1),count=110)
    init,grad=base.bare_and_slope(n,hist,q,sine)
    remainder=8*n*n*q*(1+q)/(1-q)**3 *Q(1,10**80)
    delta=grad+base.Box(-remainder.hi,remainder.hi)
    C=base.Box.cast(Q(12306,125))
    improved=C*len(hist)**3/(12*n*n)
    base.check(grad.lo>=-improved.hi and grad.hi<=improved.hi, "period bound")
    sign='+' if delta.lo>0 else '-' if delta.hi<0 else 'not resolved'
    dec=lambda i:mp.nstr(mp.mpf(i)/base.PREC,14)
    expected={17:'+',19:'-',21:'-',23:'-',25:'+',27:'+',29:'+',31:'-',33:'not resolved'}
    if k in expected:
        base.check(sign==expected[k],"large-dimensional sign regression")
    return {'Pell_index':k,'N':n,'order':len(hist),'marked_angles':len(tset),
            'bare_s1':dec((init.lo+init.hi)//2),'slope_approx':dec((grad.lo+grad.hi)//2),
            'period_bound':dec(improved.hi),'scaled_remainder_ceiling_approx':dec(remainder.hi),
            'pin_delta_sign':sign,
            'scaled_pin_delta_outward_units_1e-40':base.short_box(delta,40)}

if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--indices',type=int,nargs='+',default=[17,19,21,23,25,27,29,31,33])
    ns=args.parse_args()
    if any(k<3 or k%2==0 or k>39 for k in ns.indices):
        args.error("odd Pell index 3 to 39 for this finite check")
    base.PREC=10**160
    mp.mp.dps=180
    pi=exact_pi()
    print(json.dumps(finite_general_smith()),flush=True)
    for k in ns.indices:
        print(json.dumps(pell_row(k,pi)),flush=True)
