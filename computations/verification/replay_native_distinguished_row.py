"""Moving-anchor half-density and conditional-transfer interface tests.

Nonconstant smooth chart models and exact finite law mutations only.
No physical BGS asymptotic or certified quadrature is inferred.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import product
from collections import Counter
from mpmath import mp

stats = Counter()

def main():
    for k in range(2, 10):
        short = F(1,1000)
        long = F(1,25)
        mass = obs = corr = F(0)
        for bits in product((-1,1), repeat=k):
            sig = 1
            for b in bits:
                sig *= b
            prod = F(1)
            for b in bits:
                # One independent long word per variable; condition on its short label.
                atom = sum((1+short*b+long*f)/4 for f in (-1,1))
                assert atom == (1+short*b)/2
                prod *= atom
            mass += prod
            obs += sig*prod
            # A joint perturbed density is not a product of the one-site representatives.
            corr += sig*(1+long*sig)/(2**k)
        assert mass==1 and obs==short**k and corr==long
        stats["independent short marginal products"] += 1
        stats["correlated density mutations rejected"] += 1
    # A triangular reparametrization which creates dependence on a later
    # action variable can invalidate multiplication of vertical gains.
    for j in range(2,80):
        eps = F(1,j)
        val = sum(F(a*b,4)*(1+eps*a*b) for a,b in product((-1,1),repeat=2))
        assert val==eps and val!=eps**2
        stats["recursive-dependence mutations rejected"] += 1

    mp.dps = 70
    gauss_nodes, gauss_weights = mp.gauss_quadrature(32,"legendre")
    nodes = list(zip(gauss_nodes,gauss_weights))
    s0 = mp.mpf("0.08")
    ds = mp.mpf("1e-15")
    Delta = mp.mpf("0.02")


    def geom(a,J,t,sign,c):
        # rho(u,v)=1+c*u*v. With u=t+sign*a, solve
        # J=sign*a*(v + c*(2*t+sign*a)*v**2/4) on the small branch.
        e = sign*a
        y = J/e
        v = 2*y/(1+mp.sqrt(1+c*(2*t+e)*y))
        rt, ru = 1+c*t*v,1+c*(t+e)*v
        avg = (rt+ru)/2
        assert min(rt,ru)>mp.mpf("0.5")
        B = mp.sqrt(rt*ru)/avg
        return v,rt,ru,avg,B


    def logZ(a,J,t,sign,c):
        # Gauss-Legendre integration after logarithmic radial substitution.
        rad = mp.log(a/s0)/2
        return mp.log(a) + rad*sum(w*(geom(s0*mp.exp(rad*(x+1)),J,t,sign,c)[4]-1)
                                   for x,w in nodes)


    def weight(Z,J,t,sign,c):
        a=Z
        for _ in range(4):
            B = geom(a,J,t,sign,c)[4]
            a *= mp.exp((mp.log(Z)-logZ(a,J,t,sign,c))/B)
        v,rt,ru,avg,B = geom(a,J,t,sign,c)
        assert abs(logZ(a,J,t,sign,c)-mp.log(Z)) < mp.mpf("1e-45")
        assert abs(sign*a*(v+c*(2*t+sign*a)*v*v/4)-J)<mp.mpf("1e-58")
        der = (logZ(a+ds,J,t,sign,c)-logZ(a-ds,J,t,sign,c))/(2*ds)
        actual = mp.sqrt(rt*ru)/(a*avg*der)
        return actual,actual/mp.sqrt(rt)


    worst = mp.mpf(0)
    min_bad = mp.mpf(1)
    for sign in (-1,1):
        for c in (-2,2):
            for p in (0,3):
                t = sign*Delta*p/2
                for z in (5,7):
                    Z = Delta*z/4
                    for M in (1,4,19):
                        h = Delta**2/M
                        for i in sorted({0,M//2,M-1}):
                            val=bad=mp.mpc(0)
                            for j in range(8):
                                J = h*mp.pi*(-M+2*i+mp.mpf(j)/4)
                                w,w0 = weight(Z,J,t,sign,c)
                                assert abs(w-1)<mp.mpf("1e-25")
                                phase = mp.exp(-mp.j*J/h)/8
                                val += phase*w
                                bad += phase*w0
                                stats["chart samples"]+=1
                            worst=max(worst,abs(val))
                            assert abs(val)<mp.mpf("1e-25")
                            if p:
                                assert abs(bad)>mp.mpf("1e-8")
                                min_bad=min(min_bad,abs(bad))
                                stats["missing moving-anchor density rejected"]+=1
                            stats["complete-turn bins"]+=1
    print(dict(stats))
    print("max transformed phase residual",mp.nstr(worst,10))
    print("min omitted moving-anchor residual",mp.nstr(min_bad,10))


if __name__ == '__main__':
    main()
