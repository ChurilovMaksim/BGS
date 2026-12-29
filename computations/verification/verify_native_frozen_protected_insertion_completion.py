"""Finite local marker and reserve-contraction controls, not Gibbs/actual W6 proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import cmath
from fractions import Fraction as F
import math
import random

def run():
    rng=random.Random(30122026)
    runs=steps=contractions=repeat_checks=0
    worst=0.
    for lam in [F(57,10),F(58,10),F(59,10)]:
        for l in range(2,81):
            u,v=F(3,4),F(4,5)
            # Box scaled to radius one; strict two-sided cut margins.
            for j in range(l+1):
                assert abs(u*lam**(j-l))<=F(3,4)
                assert abs(v/lam**j)<=F(4,5)
                steps+=1
            assert v*lam>1 and u*lam>1
            runs+=1
    for _ in range(100):
        M=1024
        # A uniformly spread phase reservoir with mildly varied positive
        # absolute weights, and a frozen subset less than one-tenth mass.
        phases=[cmath.exp(2j*math.pi*j/32) for j in range(M)]
        weights=[rng.uniform(.8,1.2)*1000 for _ in range(M)]
        frozen=set(rng.sample(range(M),32))
        reserve=[j for j in range(M) if j not in frozen]
        B=sum(weights);Z=sum(weights[j] for j in reserve)
        assert B-Z <.1*B
        S2=sum(weights[j]*phases[j]**2 for j in reserve)
        assert abs(S2)/Z<.25
        target=complex(rng.uniform(-30,30),rng.uniform(-30,30))
        def evaluate(u):
            e=[1+0j]*M
            for j in reserve:
                z=1+2*u*phases[j].conjugate()/Z
                e[j]=z/abs(z)
            return sum(weights[j]*phases[j]*(e[j]-1) for j in reserve),e
        u=0j
        for j in range(15):
            val,e=evaluate(u)
            u+=target-val
        val,e=evaluate(u)
        err=abs(val-target)
        worst=max(worst,err)
        assert err<1e-9
        assert all(e[j]==1+0j for j in frozen)
        assert all(abs(abs(z)-1)<5e-16 for z in e)
        assert max(abs(z-1) for z in e)<=4*abs(u)/Z+1e-14
        for idx in rng.sample(reserve,10):
            for k in [2,3,7,30,100]:
                assert abs(e[idx]**k-1)<=k*abs(e[idx]-1)+1e-12
                repeat_checks+=1
        contractions+=1
    print(f"PASS {runs} exact protected marker runs ({steps} chart dates), {contractions} frozen-reserve first-sum contractions (worst absolute residual {worst:.3g}), {repeat_checks} repeated-phase perturbation controls")
if __name__=="__main__":
    run()
