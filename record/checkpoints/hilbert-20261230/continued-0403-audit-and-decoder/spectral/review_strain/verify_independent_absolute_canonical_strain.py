#!/usr/bin/env python3
"""Independent sharp-cluster full band sums from finite geometric progressions."""
import sys
if sys.flags.optimize: raise SystemExit("refusing disabled assertions")
import mpmath as mp
import json
from fractions import Fraction as Q
from collections import Counter
ct=Counter()
def weight(t): return 16*max(0,1-4*abs(t-Q(3,2)))**2
def sw(t): return 16*max(0,1-4*abs(t-mp.mpf('1.5')))**2
def raw(n,y): return sum(mp.mpf(weight(Q(k,n)).numerator)/weight(Q(k,n)).denominator*mp.exp(mp.j*k*y) for k in range(5*n//4,7*n//4+2))
def summ(n,y):
    # S0,S1,S2 for finite 0..n computed before Taylor or transform.
    if n<0:return [mp.mpc(0)]*3
    z=mp.exp(mp.j*y);zn=mp.exp(mp.j*(n+1)*y)
    return [(1-zn)/(1-z),(z-zn*((n+1)-n*z))/(1-z)**2,
            (z*(1+z)-zn*((n+1)**2-(2*n*n+2*n-1)*z+n*n*z*z))/(1-z)**3]
def kernel(n,y):
    def seg(a,b,A,B):
        x=summ(b,y);v=summ(a-1,y);s=[p-q for p,q in zip(x,v)]
        return 16*(A*A*s[2]+2*A*B*s[1]+B*B*s[0])/(n*n)
    return seg((5*n+3)//4,3*n//2,4,-5*n)+seg(3*n//2+1,7*n//4,-4,7*n)
def main():
    mp.mp.dps=75
    for n in (3,7,9,13,39,41,53):
        for j in range(1,11):
            y=(mp.mpf('.013')+j/19)*mp.pi
            assert abs(kernel(n,y)-raw(n,y))<mp.mpf('1e-64');ct['finite_geometric_vs_direct']+=1
    # Compare independent central quadrature against entire analytic transform.
    for r in [-20,-11,-7,-3,-1,-.3125,mp.mpf('1e-3'),.375,1,2,7,14,55]:
        q=mp.quad(lambda t:sw(t)*mp.exp(mp.j*r*t),[mp.mpf('1.25'),mp.mpf('1.5'),mp.mpf('1.75')])
        r=mp.mpf(r); w=mp.exp(mp.j*mp.mpf('1.5')*r)*(256/r**2-1024*mp.sin(r/4)/r**3)
        assert abs(q-w)<mp.mpf('1e-61');ct['independent_transform']+=1
    r0=mp.mpf(1)
    target=mp.quad(lambda t:-sw(t)*t*mp.sin(t*r0),[mp.mpf('1.25'),mp.mpf('1.5'),mp.mpf('1.75')])*r0/2
    cen=128*(mp.cos(mp.mpf('1.5'))-1)
    result=[]
    for n in (2,3,5,8,12,16,24,34,53):
        N=41**n;mp.mp.dps=90+int(5*n*1.613);q=1
        while 41*q<=mp.log(N): q*=41
        m=N//q; frac=Q(2*(m//2)*(m-m//2),m*m); A=mp.mpf(frac.numerator)/frac.denominator
        rd=r0; yd=rd/m; incd=mp.sin(yd); base=kernel(m,yd).real
        pos=A*(kernel(m,yd+incd/m).real-base);neg=A*(kernel(m,yd-incd/m).real-base)
        a=mp.sqrt(N*q); rn=(4*mp.pi/3)*mp.nint((N/a)/(4*mp.pi/3))
        assert rn>0
        y=rn/m;inc=(a/q)*mp.sin(y)
        mid=kernel(m,y).real
        mean=A*((kernel(m,y+inc/m).real+kernel(m,y-inc/m).real)/2-mid)
        # Truncation claimed sharp uses |kernel| on orientations, not |Re kernel|. 
        local_abs=A*abs(kernel(m,y))
        if n>=8:
            assert abs(pos-target)<mp.mpf('1e-7')
            assert abs(neg+target)<mp.mpf('1e-7')
            assert abs((pos+neg)/2)<mp.mpf('1e-7')
        if n>=16:
            assert abs(mean-cen)<mp.mpf('1e-6'), (n,str(mean)[:40],str(cen)[:40],str(rn)[:30],str(inc)[:30])
            assert abs(local_abs-128)<mp.mpf('1e-6')
        ct['exact_band_strain_carriers']+=1
        result.append(dict(level=n,det=mp.nstr(pos,12),det_symmetric=mp.nstr((pos+neg)/2,5),centered_boundary=mp.nstr(mean,12),local_absolute=mp.nstr(local_abs,11)))
    # Bound d(x+t h) from both sides of the wrap, including antipodes.
    from itertools import product
    for b,u,eps,t in product(range(-7,8),range(-13,14),(Q(0),Q(1,11),Q(1,3),Q(1,2)),(Q(0),Q(1,10),Q(1,2),Q(1))):
        x=Q(b,14); h=x*eps*Q(u,13); d=lambda z:min(abs(z-k) for k in (-2,-1,0,1,2))
        assert d(x+t*h)>=(1-eps)*d(x);ct['exact_wrap_distances']+=1
    print(json.dumps(dict(finite_tests=ct,radian_centered_constant=mp.nstr(cen,16),det_quadrature_target=mp.nstr(target,16),curves=result),indent=2,sort_keys=True))
main()
