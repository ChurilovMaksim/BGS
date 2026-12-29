if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import json
from random import Random


def periodic_count(points, period, x):
    n = x//period
    y = x-n*period
    return n*len(points)+sum(t<=y for t in points)


def section_sign(points, period, x):
    k=x//period
    y=x-k*period
    return (-1)**int((k+sum(t<=y for t in points))%2)


def parity_interval_integral(points, period, lag):
    cuts=sorted({Q(0),period,*points,*((q-lag)%period for q in points)})
    a=b=Q(0)
    for x,y in zip(cuts,cuts[1:]):
        u=(x+y)/2
        a+=(y-x)*section_sign(points,period,u)*section_sign(points,period,u+lag)
        n=periodic_count(points,period,u+lag)-periodic_count(points,period,u)
        b+=(y-x)*(-1)**int(n%2)
    return a/period,b/period


def main():
    rng=Random(601972); parity=bern=proj=void=0
    for n in range(1,16,2):
        for _ in range(90):
            points=sorted(Q(k,101)*n for k in rng.sample(range(1,101),n))
            L=Q(rng.randrange(-400,401),37)*n
            a,b=parity_interval_integral(points,Q(n),L)
            assert a==b
            assert a==parity_interval_integral(points,Q(n),-L)[0]
            for x in points:
                assert section_sign(points,Q(n),x+n)==-section_sign(points,Q(n),x)
            parity+=1
    for n in range(1,9):
        for _ in range(70):
            lam=[Q(rng.randrange(21),20) for _ in range(n)]
            total=Q(0);mult=Q(1)
            for x in lam:
                mult*=1-2*x
                assert (1-2*x)**2==1-4*x*(1-x)
            for bits in product(range(2),repeat=n):
                term=Q((-1)**sum(bits))
                for bit,x in zip(bits,lam):term*=x if bit else 1-x
                total+=term
            assert total==mult;bern+=1
    for _ in range(2500):
        n=rng.randrange(1,16);w=[Q(rng.randrange(1,30)) for _ in range(n)];sw=sum(w);w=[v/sw for v in w]
        b=[Q(rng.randrange(1,100),rng.randrange(1,40)) for _ in range(n)]
        s=[rng.choice((-1,1)) for _ in range(n)]
        m=sum(x*y for x,y in zip(w,b));e=sum(x*y*y for x,y in zip(w,b));c=Q(rng.randrange(-20,21),rng.randrange(1,10));B=[x*y for x,y in zip(s,b)]
        d=lambda c:sum(v*(x-c*y)**2 for v,x,y in zip(w,s,B))
        assert e*d(c)==e-m*m+(c*e-m)**2
        assert d(m/e)==1-m*m/e<=d(c)
        proj+=1
        tail=Q(rng.randrange(26),100);assert (1-tail)-tail>=Q(1,2);void+=1
    print(json.dumps({'exact_antiperiodic_parity_integrals':parity,'exact_bernoulli_parity_products':bern,'exact_weighted_projection_defect_cases':proj,'exact_empty_window_lower_bounds':void,'scope':'Finite algebra and piecewise-constant integrals only; no weak Sine limit, Fredholm asymptotic or native harmonic estimate claimed.'},sort_keys=True))

if __name__=='__main__':main()
