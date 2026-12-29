if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite separation-volume, local-middle sum and discrete-bin Gram controls; not native orbit simulation."""
import json
from pathlib import Path
from itertools import combinations
from math import comb, factorial, sin, pi
from fractions import Fraction
import cmath


def main():
    gap_checks=0
    for d in range(4,21):
        for k in range(2,min(4,d)+1):
            for ell in range(1,d//k+1):
                direct=0
                for xs in combinations(range(d),k):
                    gaps=[xs[i+1]-xs[i] for i in range(k-1)]+[d-xs[-1]+xs[0]]
                    direct+=all(v>=ell for v in gaps)
                formula=Fraction(d,k)*comb(d-k*ell+k-1,k-1)
                assert direct==formula
                gap_checks+=1
    convergence=[]
    for d in (100,1000,10000):
        for k in (2,3,4):
            kap=Fraction(1,10*k)
            ell=int(kap*d)
            mass=Fraction(d,k)*comb(d-k*ell+k-1,k-1)/d**k
            target=(1-k*kap)**(k-1)/factorial(k)
            err=abs(mass-target)
            assert err < Fraction(2,d)
            convergence.append({'d':d,'k':k,'error':float(err)})
    gram=0
    for M in (16,64,256,1024,4096):
        L=M//8
        u=[sum(cmath.exp(2j*pi*j/M) for j in range(a*L,(a+1)*L))/M for a in range(8)]
        analytic=[cmath.exp(2j*pi*(a+.5)/8)*sin(pi/8)/pi for a in range(8)]
        for a in range(8):
            formula=cmath.exp(2j*pi*(a/8+(L-1)/(2*M)))*sin(pi/8)/(M*sin(pi/M))
            assert abs(u[a]-formula)<2e-14
            assert abs(u[a]+u[(a+4)%8])<2e-14
            assert abs(u[a]-analytic[a])<1/M
            for b in range(8):
                direct=u[a]*u[b].conjugate()
                expected=analytic[a]*analytic[b].conjugate()
                assert abs(direct-expected)<1/M
                if b==(a+4)%8:
                    assert abs(direct.imag)<1e-14 and direct.real<0
                gram+=1
        assert abs(sum(u))<2e-14
    # Uniform middle-tail convergence for a polynomial chart roof:
    # phi(u,s)-phi(0,0)=u^2+s^2+u*s.
    middle_checks=0
    for lam in (5,6):
        for u,s in ((Fraction(1,20),Fraction(1,100)),(-Fraction(1,20),Fraction(1,100)),(Fraction(1,20),-Fraction(1,100))):
            target=s*s/(1-Fraction(1,lam**2))+u*u/Fraction(lam**2-1)
            for r in (1,3,8,16,32):
                total=Fraction()
                for j in range(r):
                    v=u/Fraction(lam**(r-j))
                    t=s/Fraction(lam**j)
                    total+=v*v+t*t+v*t
                expected=target*(1-Fraction(1,lam**(2*r)))+r*u*s/Fraction(lam**r)
                assert total==expected
                assert abs(total-target)<=abs(target)/lam**(2*r)+r*abs(u*s)/lam**r
                middle_checks+=1
    out={'exact_cyclic_gap_counts':gap_checks,'separation_convergence_fixtures':convergence,'discrete_complex_gram_checks':gram,'exact_middle_tail_checks':middle_checks,'scope':'finite separation, bin Gram and polynomial middle-tail models only'}
    Path(__file__).with_name('multiple_insertions_exact_bin_rank_one_gram_finite.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='separation_convergence_fixtures'},indent=2))


if __name__=='__main__':
    main()
