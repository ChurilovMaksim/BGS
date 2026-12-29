"""Finite numerical controls for clipped rank geometry; not an asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import math
import numpy as np
from verify_radial_log_energy_cost_reconstruction import make

def run():
    rng = np.random.default_rng(20261229)
    entries = configurations = radius_checks = 0
    worst_identity = 0.
    for a in [.05, .3, 1., 2., 5., 12.]:
        for n in [max(41, math.ceil(8*a)), 83, 123]:
            L, f, fp, fpp, g, gp = make(n,a)
            k=math.pi/n
            def h(x):
                x0=min(n-L,max(L,x))
                return -math.log(2*math.sin(k*x0))-k/math.tan(k*x0)*(x-x0)
            def hp(x):
                x0=min(n-L,max(L,x))
                return -k/math.tan(k*x0)
            for x in np.linspace(L,n-L,201):
                ratio=fpp(x)/(k*k/math.sin(k*x)**2)
                assert .65<=ratio<=1.2
                radius_checks+=1
            q=np.arange(n,dtype=float)
            for u in [q, np.zeros(n), np.sort(rng.uniform(0,n,n)),
                      np.sort(np.r_[np.zeros(n//2),rng.uniform(0,n,n-n//2)]),
                      np.sort(np.r_[np.zeros(n//4),q[n//4:]]),
                      np.sort(np.r_[rng.uniform(0,.01,n//2),rng.uniform(0,n,n-n//2)])]:
                v=np.array([np.roll(u,-s)-u+np.r_[np.zeros(n-s),np.full(s,n)] for s in range(1,n)])
                total_g=total_h=residual=0.
                for si, row in enumerate(v,1):
                    assert abs(sum(row)-n*si)<1e-8
                    for x in row:
                        bg=g(x)-g(si)-gp(si)*(x-si)
                        bh=h(x)-h(si)-hp(si)*(x-si)
                        assert bg>=-3e-12 and bh>=-3e-12
                        assert .65*bh-3e-12<=bg<=1.2*bh+3e-12
                        assert abs(bg-(g(n-x)-g(n-si)-gp(n-si)*(si-x)))<5e-12
                        total_g+=bg;total_h+=bh
                        residual+=f(x)-g(x);entries+=1
                direct=n*f(0)+sum(f(x) for x in v.ravel())
                clock=-n*math.log(-math.expm1(-a))
                rec=clock+total_g+residual-n*sum(f(s)-g(s) for s in range(1,n))
                err=abs(direct-rec)/max(1.,abs(direct))
                worst_identity=max(worst_identity,err)
                assert err<1e-9
                assert direct>0
                assert .65*total_h-1e-9<=total_g<=1.2*total_h+1e-9
                configurations+=1
    print(f"PASS {entries} ordered Bregman entries, {configurations} spectra, {radius_checks} curvature ratios, worst relative identity error {worst_identity:.3g}")
if __name__=="__main__":
    run()
