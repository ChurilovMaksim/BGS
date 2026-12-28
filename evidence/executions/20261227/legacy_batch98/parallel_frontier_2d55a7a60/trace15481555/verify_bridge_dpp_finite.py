"""Exact rational, combinatorial and numerical guards; no native higher gap or DPP law.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import sympy as sp


def bridge_fixture():
    p=sp.Matrix([[2,3,1],[1,2,3],[3,1,2]])/6
    I=sp.eye(2); X=sp.Matrix([[0,1],[1,0]]); Z=sp.diag(1,-1); Y=sp.Matrix([[0,-1],[1,0]])
    us=[[I,X,Y],[Z,I,X],[X,Y,Z]]
    K=sp.BlockMatrix([[p[s,q]*us[s][q] for s in range(3)] for q in range(3)]).as_explicit()
    M=K**2; P=p**2
    H=[I-sum((M[2*q:2*q+2,2*s:2*s+2].T*M[2*q:2*q+2,2*s:2*s+2]/P[s,q] for q in range(3)),sp.zeros(2)) for s in range(3)]
    expected=[sp.Matrix([[sp.Rational(833,2340),sp.Rational(61,780)],[sp.Rational(61,780),sp.Rational(71,156)]]),sp.Matrix([[sp.Rational(95,156),-sp.Rational(1,20)],[-sp.Rational(1,20),sp.Rational(331,780)]]),sp.Matrix([[sp.Rational(191,390),-sp.Rational(1,13)],[-sp.Rational(1,13),sp.Rational(913,1170)]])]
    assert H==expected
    for h,l in zip(H,[sp.Rational(3,10),sp.Rational(2,5),sp.Rational(9,20)]):
        d=h-l*I;assert d[0,0]>0 and d.det()>0
    d=sp.Rational(3,10)*sp.eye(6)-(K**3).T*(K**3)
    assert all(d[:i,:i].det()>0 for i in range(1,7))
    return {'exact_bridge_matrices':3,'leading_minors':6,'direct_norm_squared':float(np.linalg.norm(np.array(K**3,dtype=float),2)**2)}


def fejer_and_dpp():
    for k in range(1,201):
        mass=sum((1-F(abs(a),k))**2 for a in range(-(k-1),k))
        assert mass==F(2*k*k+1,3*k)
    for n in range(101):
        h=n*(n-1)//2; q=int(n>=2); triple=n*(n-1)*(n-2)//6 if n>=3 else 0
        assert 0<=h-q<=2*triple
    for j in range(101):
        d=F(j,100); v=F(1,2); strip=F(2,3)*((v+d/2)**3-v**3-(v**3-(v-d/2)**3))
        assert strip==d*d/2
        c=1-d;J=(1-c)**2/2;assert 8*J==(2*d)**2
    # Pair-density quadrature only, not a proof of the Fredholm two-hit limit.
    a,b=np.polynomial.legendre.leggauss(64);e=.003;u=e*(a+1)/2;du=e*b/2
    g=1-np.sinc(u)**2;h=float(np.sum(du*(e-u)*g)/e**4)
    assert abs(h-np.pi**2/36)<1e-5
    return {'exact_fejer_cases':200,'integer_count_cases':101,'sharp_stability_cases':101,'sine_pair_integral_over_e4':h,'e':e}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args()
    result={'status':'passed','bridge':bridge_fixture(),'fejer_dpp':fejer_and_dpp(),'scope':'Finite algebra and pair-density diagnostic, not native asymptotic or probability-law proof.'}
    txt=json.dumps(result,indent=2,sort_keys=True)
    if args.output:args.output.write_text(txt+'\n')
    print(txt)


if __name__=='__main__':main()

