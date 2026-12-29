"""Finite floating-point checks of the reconstructed radial log-energy proof.
Not a proof of the asymptotic charging step, fixed-map bounds or Lean.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import math
import random
import numpy as np

def make(n,a):
    k=math.pi/n; b=math.sinh(a/(2*n)); L=max(2.,a)
    def f(x): return a/(2*n)-math.log(2)-.5*math.log(b*b+math.sin(k*x)**2)
    def fp(x):
        z=k*x
        return -k*math.sin(z)*math.cos(z)/(b*b+math.sin(z)**2)
    def fpp(x):
        z=k*x
        return k*k*(math.sin(z)**2-b*b*math.cos(2*z))/(b*b+math.sin(z)**2)**2
    def g(x):
        if x<L: return f(L)+fp(L)*(x-L)
        if x>n-L: return f(L)+fp(L)*(n-x-L)
        return f(x)
    def gp(x):
        if x<L: return fp(L)
        if x>n-L: return -fp(L)
        return fp(x)
    return L,f,fp,fpp,g,gp

def run():
    rng=random.Random(921227)
    minorant=convexity=energy=reflection=rankcost=0
    worst_gap=worst_energy=worst_reflect=0.
    for a in [.05,.3,1.,2.,5.,12.]:
        for n in [max(41,math.ceil(a*8)),123,257]:
            L,f,fp,fpp,g,gp=make(n,a)
            assert L<n/2
            assert f(0)-g(0)>0
            prev=gp(0)
            for i in range(1001):
                x=n*i/1000
                err=max(g(x)-f(x),0);worst_gap=max(worst_gap,err)
                assert err<1e-10
                minorant+=1
                assert gp(x)>=prev-1e-10
                prev=gp(x);convexity+=1
            integer_deficit=sum(f(s)-g(s) for s in range(1,n))
            assert integer_deficit>=-1e-9
            def B(v,s): return g(v)-g(s)-gp(s)*(v-s)
            for _ in range(100):
                s=rng.randrange(1,n)
                v=rng.random()*min(n/2,s)
                q=min(s,n/2);p=max(v,L)
                # A finite check of the explicit proof-derived curvature constant,
                # not an estimate fitted to the data.
                c=math.pi**2*(n*math.sinh(a/(2*n)))**2*5/16
                # k² b² / sin⁴(kx) <= π² (N b)^2/(16 x⁴).
                R=math.log(s/max(v,L))-math.log(2)-1-c/(2*L**2)
                assert B(v,s)>=R-1e-8
                rankcost+=1
                err=abs(B(v,s)-B(n-v,n-s));worst_reflect=max(worst_reflect,err)
                assert err<1e-7
                reflection+=1
            # Clock, random simple, and repeated-label fixtures.
            for u in [list(range(n)), sorted(rng.random()*n for _ in range(n)),
                      sorted(rng.randrange(max(1,n//3))*3 for _ in range(n))]:
                # All unfolded rank pairs with multiplicities and periodic seam.
                e_pair=n*f(0); budget=0.
                for s in range(1,n):
                    for i in range(n):
                        j=i+s
                        v=u[j%n]+(n if j>=n else 0)-u[i]
                        e_pair+=f(v); budget+=B(v,s)
                e_clock=-n*math.log1p(-math.exp(-a))
                err=budget-(e_pair-e_clock+n*integer_deficit)
                worst_energy=max(worst_energy,max(0.,err))
                assert err<2e-6*n
                assert budget>=-1e-7
                if u==list(range(n)): assert abs(e_pair-e_clock)<1e-7*n
                # Independent finite Fourier sum for r=e^-a/N using a proven geometric tail.
                # ∑_{m>M} r^m |p_m|²/m <= N² r^{M+1}/[(M+1)(1-r)].
                M=math.ceil(n/a*max(38.,math.log(n)*3+20))
                ef=0.
                for lo in range(1,M+1,2048):
                    m=np.arange(lo,min(lo+2048,M+1),dtype=np.float64)
                    p=np.exp(2j*np.pi*m[:,None]*np.asarray(u)[None,:]/n).sum(axis=1)
                    ef+=float(np.sum(np.exp(-a*m/n)*np.abs(p)**2/m))
                tail=n*n*math.exp(-a*(M+1)/n)/((M+1)*(-math.expm1(-a/n)))
                assert abs(e_pair-ef)<=tail+2e-7*n
                energy+=1
    print(dict(minorant=minorant,convexity=convexity,energy=energy,reflection=reflection,rankcost=rankcost,worst_minorant=worst_gap,worst_budget=worst_energy,worst_reflection=worst_reflect))

if __name__=="__main__":
    run()
