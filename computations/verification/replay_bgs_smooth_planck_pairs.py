#!/usr/bin/env python3
"""Exact finite arithmetic for scoped BGS-TRACE-843 (not a native simulation)."""
import itertools
import json
from fractions import Fraction as F


def need(cond, what):
    if not cond:
        raise ArithmeticError(what)


def log_interval(x, terms=96):
    """Positive atanh series with geometric rational tail (x > 1)."""
    need(x > 1, "log argument")
    a = (x - 1) / (x + 1)
    s = 2 * sum((a ** (2*j+1) / (2*j+1) for j in range(terms)), F(0))
    tail = 2 * a ** (2*terms+1) / ((2*terms+1) * (1-a*a))
    return (s, s + tail)


def arithmetic():
    sqlo, sqhi = F("1.4142135623730950488"), F("1.4142135623730950489")
    need(sqlo*sqlo < 2 < sqhi*sqhi, "sqrt2 bracket")
    lamlo, lamhi = 3 + 2*sqlo, 3 + 2*sqhi
    L = log_interval(lamlo)[0]
    U = log_interval(lamhi * (1 + 9000*F(1,10**80)))[1]
    u6 = log_interval(F(6))[1]
    l58, u58 = log_interval(F("5.8"))
    u583 = log_interval(F("5.83"))[1]
    ups = F(1, 5000)  # log(1.0002) < .0002 by integration.
    need(U < F("1.763"), "Λ exponent")
    need(F(".501") + F(".280")*U < F(".99464"), "half-grid confinement")
    need(F(".501")*3 - 2 < F("-.496"), "low Moyal power, with strict log slack")
    need(F(".003") - F(".075")*l58 < F("-.128"), "cone mean")
    need(F(".003") - F(".5") + F(".560")*(u6-l58) < F("-.478"), "wrap mean")
    need(1 - F(".58")*U/2 > F(".488"), "interlaced HS exponent")
    need(L/u6 > F(".98"), "inverse Hölder exponent")
    need(F(".55")*(L/2-ups) > F(".468"), "first interlaced op term")
    need(F(".98")-F(".58")*(U/2+ups) > F(".468"), "second interlaced op term")
    # Both typical p/log N and its gap offsets approach [ .567 , .568 ].
    pa_eps = F(1,10**59)
    need(1/(U+2*pa_eps) > F(".567") and 1/(L-2*pa_eps) < F(".568"),
         "typical clock enclosure")
    need(F(".567")*(L/2-ups) > F(".478"), "first typical op term")
    need(F(".98")-F(".568")*(U/2+ups) > F(".478"), "second typical op term")
    need(F(".488")+F(".468")+F(".128")/2 == F("1.020"), "interlaced net")
    need(F(".5")+F(".478")+F(".128")/2 == F("1.042"), "typical net")
    need(-1+2*(F(".60")*U-1) < F("-.884"), "linked squared exponent")
    need(2*F(".060")*u583 < F(".5"), "exchange derivative scale")
    need(-1+8*F(".060")*u583+2*(F(".60")*U-1) < F("-.038"), "exchange squared exponent")
    need(-1+8*F(".060")*u583 < F("-.1537"), "typical exchange exponent")
    need(F(".58")-F(".560") < F(".060"), "nonempty bridge overlap")
    return {"mode": "rational atanh intervals", "series_terms": 96}


def add(u,v):
    return tuple(a+b for a,b in zip(u,v,strict=True))


def neg(u):
    return tuple(-a for a in u)


def bracket(u,v):
    return u[1]*v[0]-u[0]*v[1]


class WeylMonomial:
    """Row x has one entry zeta^(phase[x]) in col[x], zeta exp(pi*i/n)."""
    def __init__(self,n,col,phase):
        self.n=n
        self.col=tuple(col)
        self.phase=tuple(x % (2*n) for x in phase)

    def __matmul__(self,r):
        need(self.n == r.n, "mixed dimensions")
        ix=self.col
        return WeylMonomial(self.n,
                            (r.col[y] for y in ix),
                            (self.phase[x]+r.phase[y] for x,y in enumerate(ix)))

    def scaled(self,e):
        return WeylMonomial(self.n,self.col,(x+e for x in self.phase))

    def inv(self):
        pos=tuple(self.col.index(y) for y in range(self.n))
        return WeylMonomial(self.n,pos,(-self.phase[y] for y in pos))

    def __eq__(self,r):
        return (self.n,self.col,self.phase)==(r.n,r.col,r.phase)


def W(n,v):
    q,p=v
    return WeylMonomial(n,((x+p)%n for x in range(n)),(q*(2*x+p) for x in range(n)))


def chronology():
    labels=tuple(itertools.product(range(-2,3),repeat=2))
    rows={}
    for n in (5,7,9):
        e=tuple(range(n))
        a=list(e); a[1],a[2]=a[2],a[1]
        b=tuple((2*x+1)%n for x in e)
        c=tuple((x+1)%n for x in e)
        KA=WeylMonomial(n,a,(x*x+2*x for x in e))
        V=WeylMonomial(n,b,(x**3+x for x in e))
        KC=WeylMonomial(n,c,(x*x-4*x for x in e))
        need(KC @ V != V @ KC, "noncommuting test legs")
        for k,ell in itertools.product(labels,repeat=2):
            wk,wl=W(n,k),W(n,ell)
            mk,ml=W(n,neg(k)),W(n,neg(ell))
            need(wk @ wl == W(n,add(k,ell)).scaled(bracket(k,ell)), "ordinary Weyl phase")
            need(wk == W(n,(k[0]+n,k[1])).scaled(n*k[1]), "odd half sign alias")
            direct=wl @ KC @ W(n,add(k,neg(ell))) @ KA @ mk
            linked=(wl @ KC @ ml @ wk @ KA @ mk).scaled(bracket(ell,k))
            need(direct == linked, "linked merge and residual phase")
            X=V @ ml @ V.inv()
            E=X.inv() @ wk @ X @ mk
            direct=wl @ KC @ wk @ V @ ml @ KA @ mk
            exchanged=wl @ KC @ V @ ml @ V.inv() @ E @ wk @ V @ KA @ mk
            need(direct == exchanged, "noncommuting near-touching exchange")
        rows[str(n)]={"label_pairs": len(labels)**2, "equal_labels":len(labels)}
    return rows


def main():
    print(json.dumps({"arithmetic":arithmetic(),
                      "ordinary_midpoint_Weyl_chronology":chronology(),
                      "scope":"finite algebra and exponent margins only",
                      "status":"PASS"},sort_keys=True))


if __name__ == "__main__":
    main()
