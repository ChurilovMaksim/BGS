#!/usr/bin/env python3
"""Derive the literal critical polynomials, verify the finite Lean arrays.
This does not prove the WKB estimate or the geometric critical-set theorem.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import re
from pathlib import Path
import sympy as S

ROOT = Path(__file__).resolve().parents[2]
source = (ROOT/"formalization/Bgs/LegacyCriticalSquarefree.lean").read_text()
def coeffs(name):
    return list(map(int, re.search(r"def "+name+r" : List Nat :=\s*\[([^]]+)\]",source).group(1).split(",")))

x=S.symbols("x"); I=S.I
co=lambda j:(x**j+x**-j)/2
r=(1-co(7))*(1+co(1))
a=co(7)+r/10+r*(x-x**-1)/(200*I)-S.Rational(1,10)
b=(1+co(7))*(1-co(1))/100
for sign,tag,endpoints in ((-1,"Minus",(98,37)),(1,"Plus",(26,30))):
    p=S.Poly(S.expand(x**10*S.diff(a+sign*b,x)),x,extension=I)
    bp=S.Poly(S.expand(x**8*b),x,extension=I)
    assert S.gcd(p,bp).monic().as_expr()==x*x-1
    q=p.exquo(S.Poly(x*x-1,x,extension=I)).monic()
    assert q.degree()==16
    c=[]
    for v in q.all_coeffs():
        vv=S.expand(v.subs(I,10))
        c.append(int(S.numer(vv))*pow(int(S.denom(vv)),-1,101)%101)
    C=S.Poly.from_list(c,x,modulus=101)
    U=S.Poly.from_list(list(reversed(coeffs("u"+tag))),x,modulus=101)
    V=S.Poly.from_list(list(reversed(coeffs("v"+tag))),x,modulus=101)
    assert list(reversed(c))==coeffs("c"+tag)
    assert U*C+V*C.diff()==S.Poly(1,x,modulus=101)
    assert (int(C.eval(1))%101,int(C.eval(-1))%101)==endpoints
    print(tag,"literal polynomial, Bezout, and endpoint checks PASS:",endpoints)
