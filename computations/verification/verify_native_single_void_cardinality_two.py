#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools,json
import mpmath as mp

def exact_coeff_controls():
    tests=0
    for fs in itertools.product(range(-3,4),repeat=5):
        p=[1]
        for c in fs:
            nxt=[0]*(len(p)+1)
            for i,b in enumerate(p):
                nxt[i]+=b; nxt[i+1]+=b*c
            p=nxt
        assert p[2]==sum(fs[i]*fs[j] for i in range(len(fs)) for j in range(i))
        assert 2*p[2]==sum(fs)**2-sum(x*x for x in fs)
        tests+=2
    return tests

def fixture(N):
    mp.mp.dps=75
    # Finite marker values, including genuinely nonzero cubic means.
    # This is a declared Gaussian-tail toy, not a physical orbit model.
    vals=[[-2,-1,0,3],[-1,-1,-1,3],[-3,0,1,2]]
    vals=[[mp.mpf(v)/3 for v in row] for row in vals]
    qb=mp.mpf(N)**4
    qsmall=sum(sum(v*v for v in row)/4 for row in vals)
    qt=qb+qsmall
    L=mp.mpf(N)/2
    # Four discrete origins with uniform marker marginals.
    vb=[mp.mpf(N)*u for u in (-mp.mpf('0.4'),mp.mpf('.1'),mp.mpf('.35'),-mp.mpf('.05'))]
    orbit_values=[[row[(x+g)%4] for g,row in enumerate(vals)] for x in range(4)]
    phis=[vb[x]+sum(orbit_values[x]) for x in range(4)]
    expected=qt-sum(p*p for p in phis)/4
    # Integrate after natural Gaussian rescaling; omitted model-tail tails
    # |r|>18 have exponentially tiny contribution at the stated precision.
    root=mp.sqrt(qt)
    def integrand(r):
        th=r/root
        bs=[sum(mp.exp(1j*th*v) for v in row)/4 for row in vals]
        neutral=mp.exp(-qb*th*th/2)*mp.fprod(bs)
        res=0
        for x in range(4):
            fs=[mp.exp(1j*th*v)/b-1 for v,b in zip(orbit_values[x],bs)]
            pair=sum(fs[i]*fs[j] for i in range(len(fs)) for j in range(i))
            b2=neutral*((qb-vb[x]**2)*th*th/2+1j*th*vb[x]*sum(fs)+pair)
            res+=b2/4
        return mp.re(mp.exp(1j*mp.pi*th*L)*res)/(2*root)
    D=mp.quad(integrand,[-18,-9,-3,0,3,9,18])
    A=mp.sqrt(2*mp.pi/qt)*(1/qt-mp.pi**2*L**2/qt**2)*mp.exp(-mp.pi**2*L**2/(2*qt))/2
    A_numeric=mp.quad(lambda r: mp.exp(-r*r/2)*(r/root)**2*mp.cos(mp.pi*L*r/root)/(2*root),[-18,-9,-3,0,3,9,18])
    assert abs(A_numeric/A-1)<mp.mpf('1e-60')
    err=abs(2*D/A-expected)
    assert err*N<mp.mpf(10), (N,err)
    return float(err),float(err*N),float(abs(A_numeric/A-1))

def main():
    a=exact_coeff_controls()
    b=[fixture(n) for n in (41,101,401)]
    print(json.dumps(dict(status='PASS',scope='exact finite coefficient identities and declared nonnative finite marker plus analytic Gaussian-tail fixtures; no physical W6 asymptotic verification',
      exact_coefficient_controls=a,high_precision_gaussian_marker_cases=len(b),max_normalized_recovery_error=max(r[0] for r in b),max_N_scaled_recovery_error=max(r[1] for r in b),max_gaussian_A_relative_error=max(r[2] for r in b))))
if __name__=='__main__':main()
