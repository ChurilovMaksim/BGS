if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Independent exact Stieltjes convexity/root stress and finite high-precision univalent transfer."""
from fractions import Fraction as F
import mpmath as mp
import json
from collections import Counter
import math
C=Counter();worst=mp.mpf(0)
def req(v,t):
    if not v: raise ArithmeticError(t)
    C[t]+=1
def S(x,b,k,nodes):
    y=x*x
    return (b/x+k*sum(w/(y+d) for d,w in nodes),
            b/(2*x**3)+k*sum(w/(y+d)**2 for d,w in nodes),
            3*b/(8*x**5)+k*sum(w/(y+d)**3 for d,w in nodes))
def root(b,k,nodes):
    # x=b+k*x H(x^2); 1=b/x+k H; decreases strictly.
    lo=b;hi=2*b+1
    while b/hi+k*sum(w/(hi*hi+d) for d,w in nodes)>1:hi*=2
    for _ in range(90):
        x=(lo+hi)/2
        if b/x+k*sum(w/(x*x+d) for d,w in nodes)>1:lo=x
        else:hi=x
    return lo,hi
nodesets=[[(F(0),F(1))],[(F(1),F(3,5)),(F(121),F(5))],[(F(10**18),F(10**18))],
          [(F(0),F(1,111)),(F(11,7),F(7,11)),(F(2301),F(1050))]]
for t in range(31):
    nodesets.append([(F((j*j*17+t*11)%202+1,3),F((t*t+13*j)%29+1,7)) for j in range(1,2+t%4)])
for ix,nodes in enumerate(nodesets):
    for b in (F(1,3),F(2),F(25,2)):
        for k in (F(1,2),F(3,4),F(1)):
            for x in (F(1,3),F(1),F(7,3),F(9),F(100)):
                l,m,n=S(x,b,k,nodes)
                req(l*n>=m*m,'Stieltjes_second_derivative_sign')
                xx=x+F(2,7);xxx=xx+F(5,11)
                h11=1/l;h22=1/S(xx,b,k,nodes)[0];h33=1/S(xxx,b,k,nodes)[0]
                req((h22-h11)*(xxx*xxx-xx*xx)>=(h33-h22)*(xx*xx-x*x),'reciprocal_secant_concavity')
            if ix<6 or ix%8==0:
                xlo,xhi=root(b,k,nodes);x2lo,x2hi=root(2*b,2*k,nodes)
                for eps in (F(1,4096),F(1,17),F(3,4)):
                    ylo,yhi=root(b,(1+eps)*k,nodes);zlo,zhi=root((1+eps)*b,(1+eps)*k,nodes)
                    req(ylo>xhi and yhi<zhi,'coordinatewise_root_monotonicity')
                    req((yhi-xlo)**2<eps*x2lo**2,'uniform_one_sided_root_Holder')
                    req(zhi*zhi-xlo*xlo<=eps*(x2lo*x2lo-xhi*xhi),'inverse_convex_root_secant')
# Quantitative test approximation constants (exact polynomial coefficients).
for L in range(2,22):
    for i in range(L+1):
        cs=[math.comb(L,i)*math.comb(L-i,j-i)*(-1)**(j-i) for j in range(i,L+1)]
        req(sum(abs(z) for z in cs)==math.comb(L,i)*2**(L-i),'Bernstein_power_coefficients')
    req(sum(math.comb(L,i)*2**(L-i) for i in range(L+1))==3**L,'Bernstein_total_l1')
# Direct finite numerical Laplace/radial identity at a smooth Herglotz source C=1+q z.
mp.mp.dps=55
for N in (3,17):
  for b in (mp.mpf('0.4'),mp.mpf('1.7')):
    for k in (mp.mpf('0.6'),mp.mpf('0.9')):
      for q in (mp.mpf('0.19'),mp.mpf('-0.43')):
        series=mp.mpf(0)
        for p in range(1,141):
            c=mp.exp(-k*p/N)*(-k*p*q/N)**p/mp.factorial(p)
            series+=N*abs(c)**2*mp.exp(-2*b*p/N)/p
        xs=mp.mpf(0)
        for j in range(128):
            s=q*mp.cos(2*mp.pi*j/128);x=b+k
            for _ in range(49):x=b+k*(1+s*mp.exp(-x/N))
            xs+=x/128
        err=abs(2*(b+k-xs)-series);worst=max(worst,err)
        req(err<mp.mpf('1e-38'),'independent_frozen_Lagrange_series_vs_radial_root')
print(json.dumps({'scope':'exact Stieltjes, rational root enclosures, polynomial constants; independently evaluated finite Lagrange/radial transfer (not an asymptotic proof)','total':sum(C.values()),'checks':dict(C),'max_radial_recovery_error':float(worst)},sort_keys=True))
