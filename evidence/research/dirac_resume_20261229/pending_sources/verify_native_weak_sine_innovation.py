"""Independent finite tests for the exact predictive Gram costs and angular symbol."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import cmath
import itertools
import json
import math


def solve(a, b):
    a=[row[:] + [v] for row,v in zip(a,b)]; n=len(a)
    for i in range(n):
        d=a[i][i]; assert d
        a[i]=[x/d for x in a[i]]
        for j in range(n):
            if j != i:
                d=a[j][i];a[j]=[x-d*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]


def run():
    c=[Q(7,24),-Q(1,8),-Q(1,48)]
    def coeff(i):
        return c[abs(i)] if abs(i)<3 else Q()
    costs=[]; sym=cal=gram=tail=0
    s=-(4+math.sqrt(15)); ga=(4+math.sqrt(15))/48
    for p in range(25):
        mat=[[coeff(i-j) for j in range(p)] for i in range(p)]
        rhs=[coeff(p-j) for j in range(p)]
        coef=solve(mat,rhs) if p else []
        ip=c[0]-sum(x*y for x,y in zip(coef,rhs))
        n=p+2; A=sum(s**j for j in range(1,n+1)); B=sum(s**(2*j) for j in range(1,n+1))
        predicted=ga*(1+(n+B-2*A)/(n*B-A*A))
        assert abs(float(ip)-predicted)<3e-15 and float(ip)>ga
        assert abs(1-sum(coef))>0
        if costs: assert costs[-1]>ip
        costs.append(ip);gram+=1
    for q in range(2,30):
        for j in range(-2*q,2*q+1):
            t=Q(j,q)
            y=(13+12*t+7*t*t)/24
            assert y-Q(55,168)==Q(7,24)*(t+Q(6,7))**2
            if t>=-Q(2,3): assert y>=Q(73,216)
            cal+=1
    for j in range(1,281):
        t=2*math.pi*j/281;z=cmath.exp(1j*t)
        actual=(1-math.cos(t))*(4+math.cos(t))/12
        assert abs(actual-ga*abs((1-z)*(1+(4-math.sqrt(15))*z))**2)<1e-14
        sym+=1
    for j in range(-10,11):
        # Integrate the product of piecewise-linear triangles exactly on every linearity cell.
        x=Q(j,2);br=sorted(set([Q(-1),Q(0),Q(1),x-Q(1,2),x,x+Q(1,2)]))
        f=lambda t:max(Q(),Q(1)-abs(t))*max(Q(),Q(1,2)-abs(t-x))
        conv=sum((b-a)*(f(a)+4*f((a+b)/2)+f(b))/6 for a,b in zip(br,br[1:]))
        assert max(Q(),Q(1,2)-abs(x))-conv==coeff(j)
    for M in range(1,5):
        for cell in itertools.product(range(7),repeat=M):
            q=sum(cell);s0=sum(j*(j-1) for j in cell)
            if q>2*M:assert q*q<=2*M*s0
            tail+=1
    return dict(status='PASS',exact_toeplitz_real_rational_prediction_minima=gram,
                exact_triangle_convolutions=21,finite_spectral_factors=sym,
                exact_quadratic_recurrence_guards=cal,exact_cluster_tail_arrays=tail,
                strict_nonzero_cluster_multipliers=len(costs),
                scope='finite algebraic and comparator checks, not a native weak Sine limit')


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True))
