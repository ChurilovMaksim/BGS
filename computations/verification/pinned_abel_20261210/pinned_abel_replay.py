#!/usr/bin/env python3
"""Literal positive pin, s=1. A tiny finite replay, not an asymptotic test.

Route 1: exact integer Weyl orbit/commutator histograms at zero, evaluated
using pure-integer outward arithmetic, plus an analytic Taylor bound at the pin.
Route 2: independently assemble actual matrices in position space and sum
the Poisson fractions over the high-precision eigenvalues. The latter is
a cross-check and not a validated eigensolver. No statistical sampling.
"""
from __future__ import annotations
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
import argparse
import json
import mpmath as m

def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)

def coeff_real_4000(n):
    # Raw Weyl symbol, Re(c) only: both v and -v have the same sine weight.
    r4 = {0:4, 1:2, -1:2, 7:-2, -7:-2, 6:-1, -6:-1, 8:-1, -8:-1}
    c = Counter()
    for k,b in r4.items():
        c[0,k%n] += (2000 if abs(k)==7 else 0)+100*(b-(4 if k==0 else 0))
        for l in (-1,1):
            c[l%n,k%n] -= 3*b
    return c

def history(n):
    c = coeff_real_4000(n)
    out = []
    a,b,c0,d = 1,0,0,1
    inv2 = pow(2,-1,n)
    for _ in range(n**3+1):  # reaches ord_N(S), finite safe guard on tested inputs
        a,b,c0,d = (3*a+4*c0)%n,(3*b+4*d)%n,(2*a+3*c0)%n,(2*b+3*d)%n
        fix=0
        h=Counter()
        for x in range(n):
            for y in range(n):
                xx,yy=(a*x+b*y)%n,(c0*x+d*y)%n
                fix += int(x==xx and y==yy)
                t = inv2*(x*yy-y*xx)%n
                h[t] += c[((x-xx)%n,(y-yy)%n)]
        out.append((fix,h))
        if (a,b,c0,d)==(1,0,0,1):
            return out
    raise ArithmeticError("period not found")

PREC = 10**38

@dataclass(frozen=True)
class Box:
    """Closed [lo/PREC, hi/PREC]; operations round outwards using integers."""
    lo:int
    hi:int

    @staticmethod
    def from_fracs(l,u):
        return Box((l*PREC).__floor__(), (u*PREC).__ceil__())

    @staticmethod
    def cast(x):
        if isinstance(x,Box):
            return x
        return Box.from_fracs(F(x),F(x))

    def __add__(self, val):
        b=Box.cast(val)
        return Box(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __neg__(self):
        return Box(-self.hi,-self.lo)
    def __sub__(self,val):
        return self+-Box.cast(val)
    def __rsub__(self,val):
        return Box.cast(val)+-self
    def __mul__(self,val):
        b=Box.cast(val)
        pts=[i*j for i in (self.lo,self.hi) for j in (b.lo,b.hi)]
        return Box(min(pts)//PREC,-(-max(pts)//PREC))
    __rmul__=__mul__
    def __truediv__(self,val):
        b=Box.cast(val)
        check(b.lo*b.hi>0,"denominator interval contains zero")
        ps=[F(i,j) for i in (self.lo,self.hi) for j in (b.lo,b.hi)]
        return Box.from_fracs(min(ps),max(ps))
    def __rtruediv__(self,val):
        return Box.cast(val)/self
    def __pow__(self,p):
        check(isinstance(p,int) and p>=0,"noninteger/negative exponent")
        result=Box.cast(1)
        x=self
        while p:
            if p%2:
                result=result*x
            x=x*x
            p//=2
        return result

def alternating(term, ratio, count=28):
    """Bracket an alternating sum between successive partial sums.

    Used only for atan(x), exp(-x), sin(x), with positive terms decreasing
    on the explicitly stated ranges.
    """
    s=F(0)
    for k in range(count):
        s+=term
        term*=ratio(k)
    return Box.from_fracs(min(s,s+term),max(s,s+term))

def arctan_frac(x):
    return alternating(x,lambda k: -x*x*(2*k+1)/(2*k+3))

# Machin identity; truncation and arithmetic produce a genuine rational bound.
PI=16*arctan_frac(F(1,5))-4*arctan_frac(F(1,239))

def rational_sine(n,t):
    # sin(pi*a/n) mapped to the monotone first quadrant, a/n < 1/2 for odd n.
    a=2*t
    sign=1
    if a>n:
        sign=-1
        a=2*n-a
    a=min(a,n-a)
    check(0<=2*a<n, "sine quadrant")
    arg=PI*a/n
    check(2*arg.hi < PI.lo, "rational sine endpoint below pi/2")
    def at(x):
        return alternating(x,lambda k:-x*x/((2*k+2)*(2*k+3)))
    l,u=at(F(arg.lo,PREC)).lo,at(F(arg.hi,PREC)).hi
    return sign*Box(l,u)

def rational_q(n):
    x=F(2,n)
    return alternating(F(1),lambda k:-x/(k+1),count=40)

def bare_and_slope(n, hist, q, sine):
    r = len(hist)
    qr = q**r
    one = 1-qr
    base = 0
    slope = 0
    for j,(f,h) in enumerate(hist,1):
        base += q**j*f/(n*n*one)
        # d/dtau |tr_N U^j|^2 at zero divided by j.
        g = -2*sum((w*sine[t] for t,w in h.items() if w),q*0)/(4000*n)
        slope += q**j*g*(j/one+r*qr/(one**2))
    return base,slope

def dense_pair(n, tau):
    # Independent raw-coordinate construction (no Fourier list or Weyl orbit).
    z = [m.expj(2*m.pi*t/n) for t in range(n)]
    inv2 = pow(2,-1,n)
    inv8 = pow(8,-1,n)
    A = m.matrix(n)
    M = m.matrix(n)
    c7 = [m.cos(14*m.pi*j/n) for j in range(n)]
    rr = [(1-c7[j])*(1+m.cos(2*m.pi*j/n)) for j in range(n)]
    for j in range(n):
        A[j,j] = c7[j] + rr[j]/10 + rr[j]*m.sin(2*m.pi*j/n)/100 - m.mpf(1)/10
        for ell in (-1,1):
            A[j,(j+ell)%n] = rr[(j+inv2*ell)%n]*(-3-4*m.j*ell)/1000
        for k in range(n):
            M[j,k] = z[(-inv8*(3*j*j-2*j*k+3*k*k))%n]/m.sqrt(n)
    tol=m.power(10,-m.mp.dps+10)
    check(m.mnorm(A-A.H) < tol and m.mnorm(M*M.H-m.eye(n)) < tol, "matrix construction")
    lam=m.eig(m.expm(m.j*n*tau*A)*M,left=False,right=False)
    check(max(abs(abs(v)-1) for v in lam)<tol, "unit-circle residual")
    q=m.exp(-m.mpf(2)/n)
    total=0
    for v in lam:
        for w in lam:
            t=q*v*m.conj(w)
            total+=m.re(t/(1-t))
    return total/n**2

def short_box(a, places=14):
    """Printable outward **rational** endpoints in units of 10^(-places)."""
    scale=10**places
    return [a.lo*scale//PREC,-(-a.hi*scale//PREC)]

def row(n, dense):
    hist = history(n)
    qb=rational_q(n)
    ib,ig=bare_and_slope(n,hist,qb,[rational_sine(n,t) for t in range(n)])
    haar=qb*(1-qb**n)/(n*n*(1-qb)**2)  # exact finite-dimensional Haar mean
    # |A|<=2 from the row bound in position coordinates; hence |L''|<=
    # 16 N^2 sum_m m^2 q^m and Taylor remainder <= B*tau^2.
    B=8*n*n*qb*(1+qb)/(1-qb)**3
    # Bound (L(tau)-L(0))/tau directly. No subtraction of close decimals.
    rest=Box.cast(F(1,10**80))*B
    diff=ig+Box(-rest.hi,rest.hi)
    sign=lambda x: ('+' if x.lo>0 else '-' if x.hi<0 else 'unknown')
    # 'away/toward' needs the direction *and* assurance of no crossing.
    bareSide=ib-haar
    pinnedSide=bareSide+Box.cast(F(1,10**80))*diff
    direction='unknown'
    if sign(bareSide)==sign(pinnedSide)!='unknown' and sign(diff)!='unknown':
        direction='away' if sign(diff)==sign(bareSide) else 'toward'
    show=lambda v:m.nstr(v,24)
    def dec_box(a):
        return show((m.mpf(a.lo)+a.hi)/(2*PREC))
    out={'N':n,'ord(S)':len(hist),'L_bare_s1':dec_box(ib),'finite_Haar_s1':dec_box(haar),
         'B_integer_upper':-(-B.hi//PREC),
         'pin_difference_over_tau_interval_units_1e-14':short_box(diff),
         'pin_difference_sign':sign(diff),'direction_relative_to_finite_Haar':direction}
    if dense:
        tau=m.mpf(10)**-80
        base,grad=bare_and_slope(n,hist,m.exp(-m.mpf(2)/n),
                                 [m.sinpi(m.mpf(2)*t/n) for t in range(n)])
        d0 = dense_pair(n,0)
        dt = dense_pair(n,tau)
        digit_guard=m.power(10,-m.mp.dps+12)
        check(abs(d0-base)<digit_guard,"bare trace/eigen mismatch")
        remainder=m.mpf(B.hi)/PREC*tau**2
        check(abs(dt-d0-tau*grad)<=remainder+digit_guard,"pinned Taylor enclosure")
        check(m.mpf(diff.lo)/PREC-digit_guard/tau<=(dt-d0)/tau<=m.mpf(diff.hi)/PREC+digit_guard/tau,
              "pinned rational enclosure")
        out['dense_pin_minus_bare']=show(dt-d0)
        out['dense_residual_over_tau2']=show((dt-d0-tau*grad)/tau**2)
    if n==7: # exact A_7=(9/10) I, hence statistic independent of tau
        out['pin_difference_sign']='identically zero (scalar kick)'
        out['direction_relative_to_finite_Haar']='unchanged'
        if dense:
            check(abs(dt-d0)<digit_guard,"scalar control")
    expected={3:('+','toward'),5:('+','toward'),7:('identically zero (scalar kick)','unchanged'),
              9:('-','away'),13:('-','away'),15:('+','away'),21:('-','toward')}
    if n in expected:
        check((out['pin_difference_sign'],out['direction_relative_to_finite_Haar'])==expected[n],
              "fixed certified signs")
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dimensions',type=int,nargs='+',default=[3,5,7,9,13,15,21])
    ap.add_argument('--dps',type=int,default=200)
    ap.add_argument('--no-dense',action='store_true')
    ns=ap.parse_args()
    if ns.dps<185 or any(n<3 or n%2==0 or n>131 for n in ns.dimensions):
        ap.error("185+ digits, odd N between 3 and 131 for this finite check")
    m.mp.dps=ns.dps
    print(json.dumps({'mpmath':m.__version__,'decimal_digits':ns.dps,'s':1,'tau':'1e-80'}))
    for n in ns.dimensions:
        print(json.dumps(row(n,not ns.no_dense)),flush=True)
