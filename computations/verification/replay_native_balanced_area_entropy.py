#!/usr/bin/env python3
"""Exact finite regression for balanced-cycle power arithmetic and schedule counting.

No floating-point arithmetic, orbit simulation, analytical kernel bound,
dynamical representation coverage, or BGS limit is tested here.
"""
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial

def check(condition, message):
    if not condition:
        raise AssertionError(message)

exponents = 0
min_margin = None
for ell in range(2, 129):
    for h in range(2 * ell + 1):
        if h >= ell:
            exponent = 360 * (2 * ell - h) + 700 * h
            check(exponent >= 1060 * ell, "high branch")
            min_margin = min(exponent - 1001 * ell, min_margin if min_margin is not None else exponent)
            exponents += 1
        else:
            for j in range(ell-h+1):
                if 10*(h+j) >= ell:
                    exponent = 1000*ell + 60*h + 20*j
                    check(exponent >= 1002*ell, "mixed branch")
                else:
                    # At least (ell - 2(h+j))/3 good nonadjacent positions.
                    good = ell - 2*(h+j)
                    check(4*((good+2)//3) >= ell, "independent set budget")
                    exponent = 1000*ell - 300*h + 20*j + 175*ell
                    check(exponent > 1145*ell, "second-boundary branch")
                check(exponent >= 1001*ell, "uniform saving")
                min_margin = min(exponent-1001*ell, min_margin if min_margin is not None else exponent)
                exponents += 1

entropy = 0
for m in range(1,151):
    for k in range(1,m+1):
        count=comb(m-1,k-1)*factorial(k-1)
        check(count <= m**(k-1), "duration/permutation bound")
        entropy += 1

# For small k verify a k-cycle encoded by its sequence starting at 0.
# The two permutations have no common edge; cycles of sigma^{-1}tau
# encode the alternating bipartite components and cannot have length 1.
admitted=0
for k in range(3,10):
    local=0
    for rest in permutations(range(1,k)):
        seq=(0,)+rest
        tau={seq[i]:seq[(i+1)%k] for i in range(k)}
        if any(tau[i] == (i+1)%k for i in range(k)):
            continue
        local+=1
        seen=set()
        for i in range(k):
            if i in seen: continue
            v=i; length=0
            while v not in seen:
                seen.add(v); length+=1; v=(tau[v]-1)%k
            check(v==i and length>=2, "cycle component")
    if k%2==0 and k>=4:
        check(local >= factorial(k//2-2)**2, "parity cycle lower count")
    admitted+=local

lower=Q(98,102)*Q(98,100)
upper=Q(102,98)**2*Q(402,100)/5
check(lower>Q(94,100)>Q(90,100)>Q(872,1000)>upper,"intrinsic threshold margins")
# Critical compact-area schedule ratio and logarithmic margin. Taylor
# upper bound exp(6/5) via tail ratios <= (6/5)/13 for terms degree >=12.
r = Q(25)*Q(68,10000)*Q(7,4)
check(r == Q(119,400), "critical entropy ratio")
t = Q(6,5)
exp_upper = sum((t**j/Q(factorial(j)) for j in range(12)), Q(0)) + t**12/Q(factorial(12))/(1-t/13)
check(r*exp_upper < 1, "critical exponent beats N^1 and N^(-1/5)")
print(f"balanced kernel exponent cases: {exponents}; minimum scaled margin: {min_margin}")
print(f"duration/permutation integer counts: {entropy}")
print(f"small admitted cyclic schedules: {admitted}")
print(f"exact seam lower={lower}; exact interior upper={upper}")
print(f"critical entropy ratio={r}, exact exp(6/5) upper-bound check PASS")
print("PASS: finite arithmetic/graph regression only; no analytical or canonical limit assertion.")
