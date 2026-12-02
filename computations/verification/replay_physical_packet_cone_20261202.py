#!/usr/bin/env python3
"""Exact finite cone and degree checks, not the physical analytic estimate."""

def need(value, message):
    if not value:
        raise ArithmeticError(message)

def main():
    from fractions import Fraction as Q
    from itertools import product
    h=Q(1,100);lo=Q(2,3);hi=Q(3,4);b0=Q(28,5)
    corners=0
    for de in product((-h,h),repeat=4):
        a,b,c,d=3+de[0],4+de[1],2+de[2],3+de[3]
        for r in (lo,hi):
            k=a+b*r; slope=(c+d*r)/k
            need(k>b0 and lo<slope<hi, "finite fixture")
            need(abs(a*d-b*c)/k**2<Q(1,20), "finite fixture")
            for ee in product((-h,h),repeat=2):
                need(Q(97,100)<1+ee[0]+ee[1]*r<Q(103,100), "finite fixture")
                corners+=1
    margin=Q(97,100)-4*Q(103,100)/(b0-1)
    need(margin>Q(7,100), "finite fixture")
    cnt=0
    for L in range(1,6):
        for w in product(range(-4,5),repeat=L):
            if not any(w): continue
            x,y=3,2; total=0
            for s in w:
                if s: last=s;z=x
                total+=s*x;x,y=3*x+4*y,2*x+3*y
            need(total*last>0 and abs(total)>margin*z, "finite fixture");cnt+=1
    print(dict(exact_cone_and_gradient_corners=corners,checked_signed_degree_words=cnt,strict_margin=str(margin)))


if __name__ == "__main__":
    main()
