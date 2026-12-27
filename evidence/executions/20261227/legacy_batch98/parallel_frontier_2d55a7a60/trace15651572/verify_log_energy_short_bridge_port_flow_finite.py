"""Finite logarithmic-energy, bridge and port-flow guards (not native limits)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import sympy as sp

def verify():
    N=41**33
    s=F(41,5)*sum((1-F(2*k,41))*(1-F(717,20000)*k*k)**2/k for k in range(1,6))
    assert s==F(68097454289,6000000000)
    assert s-F(6,5)-F(2,5*N)>F(101,10)
    W=sp.Matrix([[sp.Rational(29,45),-sp.Rational(4,9),sp.Rational(28,45)],[sp.Rational(28,45),sp.Rational(7,9),-sp.Rational(4,45)],[-sp.Rational(4,9),sp.Rational(4,9),sp.Rational(7,9)]])
    assert W.T*W==sp.eye(3)
    A=W[1:,1:];v=(sp.eye(4)-sp.kronecker_product(A,A)).det()
    assert v==sp.Rational(16384,455625)
    z=sp.symbols('z');p=W.charpoly(z).as_expr();q=A.charpoly(z).as_expr()
    qrev=sp.expand(z**2*q.subs(z,1/z))
    assert sp.expand(p-z*q+qrev)==0
    assert v==sp.Rational(1024,625)*sp.Rational(16,729)
    rng=np.random.default_rng(20261226);err=0.
    for n in (3,5,9):
        for _ in range(30):
            M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U,_=np.linalg.qr(M)
            r=.6;R=np.linalg.inv(np.eye(n)-r*U);Q=R[:2,:2];T=np.eye(2)-np.linalg.inv(Q)
            FF=np.linalg.inv(Q)@R[:2,:]; GG=(R-np.eye(n))[:,:2]@np.linalg.inv(Q)
            e=max(np.linalg.norm((1-r*r)*FF@FF.conj().T-(np.eye(2)-T@T.conj().T)),np.linalg.norm((1-r*r)*GG.conj().T@GG-r*r*(np.eye(2)-T.conj().T@T)))
            err=max(err,float(e));assert e<1e-12
    return {'native_finite_lower_rational':str(s),'rational_resultant':str(v),'port_fixtures':90,'port_max_error':err}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args();d=verify();print(json.dumps(d,indent=2))
    if a.output:Path(a.output).write_text(json.dumps(d,indent=2)+'\n')

