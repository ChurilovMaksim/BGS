#!/usr/bin/env python3
"""Directed exact constants for the two finite native microscopic statements.

This verifier checks the transport arithmetic and the finite kernel/renewal
constant budgets, not the analytic transfer theorem or the W1 input.
"""
from fractions import Fraction as Q
import json

p = 41
levels = [(30, 1345, 10**12), (31, 353, 10**9), (32, 965, 10**7)]
A = 10**6
eps_upper = Q(1, 500)
eps_lower = Q(5, 820) / Q(22, 7)
if not (Q(5, 820) / Q(31, 10) < eps_upper and eps_lower < eps_upper):
    raise ArithmeticError("radian/turn guards")

# Original squared-sample tent and exact finite angular constants.
if not (
    Q(22, 7)**2 / 2 < 5
    and Q(20, 3) < 7
    and Q(512) / Q(99, 100)**2 < 523
    and Q(523, 3) < 175
    and Q(4096, 3) < 1368
    and Q(8, 3)**13 > Q(A, 4)
    and Q(A, 4 * p**30) < Q(1, 100)
    and Q(128, 1) * Q(22, 7)**2 < 1280
):
    raise ArithmeticError("physical angular guard")
# Weighted tent area, normalized variance and symmetric reciprocal envelope.
if not Q(16, 9) * (1 + Q(36, 35)*Q(1, 360)) == Q(312, 175):
    raise ArithmeticError("reciprocal moment")
if not (Q(64, 3) < 28):
    raise ArithmeticError("variation guard")

energy_floors = [2172712406, 2172481347, 2114292525]
near_margins = [Q(6,5), Q(6,5), Q(31,50)]
results = []

def flo(x, scale):
    return x.numerator * scale // x.denominator

for i, (n, u, v) in enumerate(levels):
    N = p**n
    T = 5 * p**(n-1)
    c = Q(u, v)
    dmax = 8*n + 1
    # Count center atoms exactly by valuations: finite shifts, no enumeration of N.
    groups = [(T//p**r - T//p**(r+1), 8*(r+1)) for r in range(n-1)]
    groups += [(T//p**(n-1)-1, 8*n), (1, 8*n+1)]
    if not (sum(g for g,d in groups)==T and sum(g*d for g,d in groups)==N):
        raise ArithmeticError("bare multiplicities")
    dsq = sum(g*d*d for g,d in groups)
    if not Q(dsq-N) == Q(37,5)*(N-1):
        raise ArithmeticError("exact same-center identity")
    lower = Q(280,41)-14*c/eps_lower
    upper = Q(dsq-N,N) + 8*dmax*c/(1-eps_upper)
    if not (lower > Q(61329,10000) and upper < Q(7598802,1000000)):
        raise ArithmeticError("tiny true pair count")
    if not (Q(dsq,N)<Q(8401,1000) and 8*dmax*c < Q(199,1000)
            and 3*Q(8401,1000)+Q(199,1000)<26
            and Q(10,82*3)*Q(8401,1000)<Q(35,100)
            and Q(104,3)<35):
        raise ArithmeticError("all-scale finite gap count")

    clock = Q(0)
    counts = []
    for j in (0,1):
        P = p**(j+1)
        num = 0
        count = 0
        for k in range((P+3)//4, (7*P)//20+1):
            if j and k%p==0:
                continue
            tent = 4*P-8*abs(10*k-3*P)
            movement = 7*v-44*u*k
            if not (tent > 0 and movement > 0):
                raise ArithmeticError("retained actual clock positivity")
            num += (tent*movement)**2
            count += 1
        counts.append(count)
        clock += Q(num,P*P*p**(2*j)*(7*v)**2)
    if counts != [4,164] or flo(clock,10**8)!=energy_floors[i]:
        raise ArithmeticError("actual transport clock lower")
    angular = (20*(7+175*13)+1280)*(Q(35,A*A)+Q(14,10*A))+Q(1368,A)+Q(60,N)
    qlow = Q(energy_floors[i],10**8)-16-Q(8,3)-Q(312,175)-angular
    if not (angular < Q(671,10000) and qlow > near_margins[i]):
        raise ArithmeticError("selected actual nonlinear lower")
    results.append({
        "n":n, "clock_counts":counts,
        "pair_lower_floor_1e24":str(flo(lower,10**24)),
        "pair_upper_floor_1e24":str(flo(upper,10**24)),
        "V_lower_floor_1e8":energy_floors[i],
        "angular_error_upper_floor_1e12":flo(angular,10**12),
        "selected_lower_floor_1e9":flo(qlow,10**9),
    })
print(json.dumps({"levels":results,"pair_radian_radius_scaled":"1/10",
                  "selected_radian_radius_scaled":A},sort_keys=True,indent=2))
