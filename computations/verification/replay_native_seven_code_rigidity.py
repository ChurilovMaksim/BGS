#!/usr/bin/env python3
"""Exact arithmetic guards for the native seven-cell code theorem.

This verifies a finite arithmetic certificate, not the spectral form factor
or the classical conjugacy. All guard failures survive python -OO.
"""
import json
from functools import lru_cache
from math import factorial, isqrt

S = 10**70


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def ceil(n, d):
    return -((-n) // d)


def rat(n, d=1):
    return n*S//d, ceil(n*S, d)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def neg(x):
    return -x[1], -x[0]


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    t = [i*j for i in x for j in y]
    return min(t)//S, ceil(max(t), S)


def div(x, y):
    check(y[0] > 0, "positive denominator")
    return mul(x, (S*S//y[1], ceil(S*S, y[0])))


def divi(x, k):
    return x[0]//k, ceil(x[1], k)


def power(x, n):
    t = rat(1)
    for _ in range(n):
        t = mul(t, x)
    return t


def atan_inv(n):
    t = rat(0)
    for j in range(82):
        u = rat(1, (2*j+1)*n**(2*j+1))
        t = add(t, neg(u) if j%2 else u)
    check(S < 165*n**165, "atan remainder")
    return t[0]-1, t[1]+1


PI = sub(mul(rat(16), atan_inv(5)), mul(rat(4), atan_inv(239)))
SQ2_LO = isqrt(2*S*S)
SQ2 = (SQ2_LO, SQ2_LO+1)
R = sub(rat(3), mul(rat(2), SQ2))
A = div(rat(1), mul(rat(4), SQ2))
ONE = rat(1)


@lru_cache(None)
def trig(num, den):
    num %= den
    if 2*num > den:
        num -= den
    z = mul(PI, rat(2*num, den))
    zz = mul(z, z)
    st, ct = z, ONE
    ss = cs = rat(0)
    for j in range(43):
        ss = add(ss, neg(st) if j%2 else st)
        cs = add(cs, neg(ct) if j%2 else ct)
        st, ct = mul(st, zz), mul(ct, zz)
        st, ct = divi(st, (2*j+2)*(2*j+3)), divi(ct, (2*j+1)*(2*j+2))
    check(4**86*S < factorial(86), "trig remainder")
    return (ss[0]-1, ss[1]+1), (cs[0]-1, cs[1]+1)


def r_data(q, den):
    s, c = trig(q, den)
    s7, c7 = trig(7*q, den)
    b = mul(sub(ONE, c7), add(ONE, c))
    db = sub(mul(rat(7), mul(s7, add(ONE, c))), mul(sub(ONE, c7), s))
    return b, db, s, c, s7


def response(root, den, ell):
    q, p = root
    sites = []
    for t in range(6):
        sites.append((q, p))
        q, p = (3*q-4*p) % den, (-2*q+3*p) % den
    check((q, p) == root and len(set(sites)) == 6, "bare period 6")
    force = []
    for t, (q, p) in enumerate(sites):
        b, db, sq, cq, s7 = r_data(q, den)
        rs, drs, *_ = r_data(q+den//2, den)
        sp, cp = trig(p+(-1)**t * ell * (den//4), den)
        ca = add(mul(rat(-3,5), cp), mul(rat(4,5), sp))
        sa = sub(mul(rat(-3,5), sp), mul(rat(4,5), cp))
        horizontal = divi(mul(rs, sa), 100)
        vertical = add(mul(rat(-7), s7), divi(db, 10))
        vertical = add(vertical, divi(add(mul(db, sq), mul(b, cq)), 100))
        vertical = add(vertical, divi(mul(drs, ca), 100))
        force.append((horizontal, vertical))
    t = rat(0)
    for j, (h, v) in enumerate(force):
        gij = mul(A, div(add(power(R,j),power(R,6-j)), sub(ONE,power(R,6))))
        u = sub(add(mul(rat(3),h),mul(rat(4),v)),force[(j+1)%6][0])
        t = add(t,mul(gij,u))
    return t


def interval_guards():
    # Coordinates (1/14, 31/35) with denominator divisible by four.
    certified = ((1342344,1342345), (397186,397187),
                 (-1847105,-1847104),(-901947,-901946))
    for ell, (lo, hi) in enumerate(certified):
        x = response((10,124),140,ell)
        check(x[0] >= rat(lo,10**8)[0] and x[1] <= rat(hi,10**8)[1],
              "deck mismatch first-order interval")
    lower = [sub(A,div(mul(rat(2),mul(A,power(R,2))),sub(ONE,R))),
             sub(mul(A,sub(ONE,R)),div(mul(rat(2),mul(A,power(R,3))),sub(ONE,R)))]
    for x, target in zip(lower, (rat(164,1000), rat(144,1000))):
        check(x[0] > target[1], "five-symbol Green gap")
    check(7*143*6 - (1000-286) < 6000, "adjacent equal nonzero digits")
    return certified


def qa(x, y):
    return x[0]+y[0], x[1]+y[1]


def qs(x, n):
    return x[0]*n,x[1]*n


def qm(x, y):
    return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def sign(x):
    u,v=x
    if not u:
        return (v>0)-(v<0)
    if not v or (u>0)==(v>0):
        return 1 if u>0 else -1
    return ((u>0)-(u<0)) if u*u>2*v*v else ((v>0)-(v<0))


def period(w):
    m=len(w)
    return next(d for d in range(1,m+1) if m%d==0 and
                all(x==w[(i+d)%m] for i,x in enumerate(w)))


def binary_guards():
    rr, oo, ss=(3,-2),(1,0),(0,1)
    pp=[oo]
    for j in range(13):
        pp.append(qm(pp[-1],rr))
    words=coordinates=constants=even_necklaces=0
    for m in range(1,14):
        seen={}
        den=qs(qa(oo,qs(pp[m],-1)),2)
        co=[qm(ss,qa(pp[j],pp[m-j])) for j in range(m)]
        count=0
        for mask in range(1<<m):
            w=tuple((mask>>j)&1 for j in range(m))
            c=tuple(2*w[t]-w[(t-1)%m]-w[(t+1)%m] for t in range(m))
            for t, label in enumerate(c):
                v=den if w[t] else (0,0)
                for j in range(m):
                    if w[(t+j)%m]:
                        v=qa(v,qs(co[j],-1))
                u=qa(qs(v,175),qs(den,-25*label))
                check(sign(qa(qs(den,9),u))>0 and sign(qa(qs(den,9),qs(u,-1)))>0,
                      "strict 1/50 cell margin")
                coordinates += 1
            if c in seen:
                check(mask==(1<<m)-1 and seen[c]==0, "only constant collision")
                constants+=1
            else:
                seen[c]=mask
            per=period(w)
            check(per==period(c),"same least period")
            count+=per==m
            words+=1
        if m%2==0:
            check(count%m==0,"necklace divisor")
            even_necklaces+=count//m
    return [words,coordinates,constants,even_necklaces]


def modular_guards():
    for den,exponent in [(28,6),(8,4)]:
        for q,p in [(1,0),(0,1)]:
            v=(q,p)
            for _ in range(exponent):
                q,p=(3*q-4*p)%den,(-2*q+3*p)%den
            check((q,p)==v,"period skeleton")
    for ell in (1,2,3):
        q,p=0,ell
        for _ in range(4):
            q2,p2=0,(-p)%4
            centered=lambda x:x-4 if x>=2 else x
            check(-4*centered(p)!=0,"all vertical deck digits nonzero")
            q,p=q2,p2
    return 16


def main():
    receipt={"deck_response_intervals_in_units_1e-8":interval_guards(),
             "binary_words_positions_constant_collisions_even_necklaces":binary_guards(),
             "modular_checks":modular_guards()}
    print(json.dumps(receipt,sort_keys=True))


if __name__ == "__main__":
    main()
