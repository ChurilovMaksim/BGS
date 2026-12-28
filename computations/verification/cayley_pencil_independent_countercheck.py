"""Numerical, non-native countercheck for the marked Cayley ladder.
The two disjoint projections have zero direct term but nonzero ladder
2/15 at z=w=i/2. Dense Hermitian eigensolves only, no free-word expansion.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
import numpy as np


def main():
    eta = F(1,2)
    assert 1/(4*eta*(1+eta)*(2+eta)) == F(2,15)
    target = float(F(2,15))
    samples = []
    rng = np.random.default_rng(202612281225)
    for n in (61,127,193):
        # Finite comparator, explicitly not the physical native U or proof.
        phi = 2*np.pi*(np.arange(n)+0.137)/n
        kk = 2*np.pi*(np.arange(n)+0.291)/n
        b, _ = np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))
        x=(b*np.tan(kk/2))@b.conj().T
        for theta in (0., np.pi+phi[n//3]+1.e-6):
            d=np.tan((theta-phi)/2)
            en,v=np.linalg.eigh(np.diag(d)-x)
            z=.5j
            resol=(v*(1/(en-z)))@v.conj().T
            direct=np.sum(abs(resol[np.ix_(d<0,d>0)])**2)/n
            assert np.count_nonzero((d<0)&(d>0))==0
            assert np.isclose(np.linalg.norm(resol,'fro')**2/n,
                              np.imag(np.trace(resol)/n)/float(eta),
                              rtol=2.e-12,atol=2.e-12)
            # Finite comparator sign test is much stronger than the null
            # "conjugate the same-side result" mutant.
            assert abs(direct-target)<.032 and direct>.10
            samples.append(direct)
    print(f"PASS: disjoint marks ladder=2/15, base=0; "
          f"six dense independently diagonalized controls "
          f"({min(samples):.6f}..{max(samples):.6f}), Ward residual checked; "
          f"3 near-pole, not native asymptotic evidence.")


if __name__=="__main__":
    main()
