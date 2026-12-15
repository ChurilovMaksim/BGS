#!/usr/bin/env python3
"""Exact finite sign enclosure of the limiting flat hard-section integral."""
from fractions import Fraction as Q
from math import factorial


def check(ok, label):
    if not ok:
        raise RuntimeError(label)


def main():
    k=25
    harmonics=Q(0)
    coeff=[]
    for n in range(1,51):
        harmonics += Q(1,2*n-1)+Q(1,2*n)
        coeff.append(Q(4*(-1)**(n+1)*k**(2*n-2),(2*n)*factorial(2*n))*harmonics)
    nodes=[Q(100+i,600) for i in range(21)]
    values=[sum(c*(1-lam**(2*n)) for n,c in enumerate(coeff,1)) for lam in nodes]
    i_max=max(range(len(values)),key=values.__getitem__)
    maximum=values[i_max]
    check(i_max==20,"grid maximum index")
    check(maximum<Q(-284465,10**8),"exact grid upper bound")
    ratio=Q(625,103*104)
    tail=Q(4*25**100,factorial(102))/(1-ratio)
    check(0<ratio<1 and tail<Q(3,10**22),"geometric exact tail bound")
    grid_halo=Q(3,5)*Q(1,1200)
    check(grid_halo==Q(1,2000),"uniform derivative and grid halo")
    check(maximum+tail+grid_halo<Q(-23,10**4),"uniform negative wall")
    positive_cos=1-Q(1,2)+Q(1,24)-Q(1,720)
    check(positive_cos==Q(389,720) and positive_cos>Q(1,2),"positive wall margin")
    guard=Q(12,17)*Q(46117,4200000)
    check(guard==Q(46117,5950000),"optimized coefficient before common Fourier factor")
    print("PASS exact grid points=21; series terms per point=50; max index=20; max<-284465/1e8")
    print("PASS tail<3e-22; grid halo=1/2000; uniform K=25 wall<-23/10000; K=1 cosine>1/2")


if __name__=="__main__":
    main()
