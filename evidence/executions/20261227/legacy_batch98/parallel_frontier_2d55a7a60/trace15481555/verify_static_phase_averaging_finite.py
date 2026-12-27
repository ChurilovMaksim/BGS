"""Finite diagnostics for static-carrier determinant and angular averaging.

Exact symbolic identities, finite prime-character matrix at q=41, and seeded
floating adversarial unitaries. No asymptotic or literal physical tightness
conclusion is certified by this replay.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import json
from pathlib import Path
import argparse
import numpy as np
import sympy as sp


def exact_fixture():
    i = sp.I
    v = sp.Matrix([1, 2, 2])
    o = sp.eye(3) - 2 * v * v.T / 9
    eig = [sp.Integer(1), sp.Integer(-1), (3+4*i)/5]
    eta = (5+12*i)/13
    q = o * sp.diag(*[eta*t for t in eig]) * o.T
    V = sp.simplify(sp.conjugate(eta)*q)
    a, b, c, d = V[:1,:1], V[:1,1:], V[1:,:1], V[1:,1:]
    w = sp.simplify(d+c*(sp.eye(1)-a).inv()*b)
    assert sp.simplify(w.H*w-sp.eye(2)) == sp.zeros(2)
    assert sp.simplify(w.charpoly().as_expr().subs(w.charpoly().gen,1)) == 0
    for z in [sp.Rational(1,2)+i/4, sp.Rational(999,1000), sp.Rational(3,5)-i/5]:
        L = ((sp.eye(3)-V)*(sp.eye(3)-z*V).inv())[:1,:1]
        rhs = (sp.eye(1)-a).det()*(sp.eye(2)-z*w).det()/(sp.eye(3)-z*V).det()
        assert sp.simplify(L.det()-rhs) == 0
        for l in eig:
            f=(1-l)/(1-z*l)
            assert sp.simplify(2*sp.re((1-z)*f)-(1-z*sp.conjugate(z))*f*sp.conjugate(f)) == 0
    assert sp.simplify(1-o[0,0]**2-sp.Rational(32,81)) == 0
    return {'complex_z':3,'scalar_circle_cases':9,'carrier':'(5+12i)/13','endpoint':'32/81'}


def exact_paley():
    q=41
    squares={k*k % q for k in range(1,q)}
    k=np.array([[0 if x==y else 1 if (x-y)%q in squares else -1 for y in range(q)] for x in range(q)],dtype=np.int64)
    assert np.array_equal(k@k,q*np.eye(q,dtype=np.int64)-np.ones((q,q),dtype=np.int64))
    assert np.array_equal(k.sum(axis=1),np.zeros(q,dtype=np.int64))
    return {'prime':q,'matrix_entries':int(q*q)}


def unitary(rng,n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    s=np.diag(r); return q*(s/abs(s))


def floating_fixtures():
    rng=np.random.default_rng(20261226)
    max_det,max_cayley,max_unitary=0.,0.,0.
    checked=0; count_checks=0
    for n,p in [(6,2),(11,3),(20,7)]:
        for trial in range(6):
            v0=unitary(rng,n)
            t=rng.uniform(-np.pi,np.pi,size=n)
            stationary=trial%3; t[:stationary]=0
            t[-1]=np.pi
            # Carry explicit centered graph at an arbitrary nonreal carrier.
            V=v0@np.diag(np.exp(1j*t))@v0.conj().T
            A,B,C,D=V[:p,:p],V[:p,p:],V[p:,:p],V[p:,p:]
            if np.linalg.norm(A,2)>0.999: continue
            W=D+C@np.linalg.solve(np.eye(p)-A,B)
            max_unitary=max(max_unitary,float(np.linalg.norm(W.conj().T@W-np.eye(n-p))))
            for z in [.4+.2j,.999*np.exp(1e-3j),.94*np.exp(-.15j)]:
                L=((np.eye(n)-V)@np.linalg.inv(np.eye(n)-z*V))[:p,:p]
                rhs=np.linalg.det(np.eye(p)-A)*np.linalg.det(np.eye(n-p)-z*W)/np.linalg.det(np.eye(n)-z*V)
                max_det=max(max_det,float(abs(np.linalg.det(L)-rhs))); checked+=1
            angles=np.angle(np.linalg.eigvals(W)); nonw=angles[np.abs(angles)>1e-8]; nonv=t[np.abs(t)>1e-8]
            assert len(nonw)==len(nonv)-p
            for u in [.13,.4,1.1,2.1,3.0]:
                for sign in [-1,1]:
                    diff=np.count_nonzero((sign*nonv>0)&(sign*nonv<=u))-np.count_nonzero((sign*nonw>0)&(sign*nonw<=u))
                    assert 0<=diff<=p; count_checks+=1
            if stationary==0:
                hv=-1j*(2*np.linalg.inv(np.eye(n)-V)-np.eye(n))
                hw=-1j*(2*np.linalg.inv(np.eye(n-p)-W)-np.eye(n-p))
                max_cayley=max(max_cayley,float(np.linalg.norm(hw-hv[p:,p:])/max(1,np.linalg.norm(hw))))
    assert max_det<1e-7 and max_cayley<1e-7 and max_unitary<1e-8 and checked>=30
    return {'determinants':checked,'count_inequalities':count_checks,'max_det_error':max_det,'max_cayley_relative_error':max_cayley,'max_unitary_error':max_unitary}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args()
    result={'status':'passed','exact':exact_fixture(),'paley':exact_paley(),'numerical':floating_fixtures(),'nonclaim':'No literal spectral limit or tightness established.'}
    out=json.dumps(result,indent=2,sort_keys=True)
    if args.output: args.output.write_text(out+'\n')
    print(out)


if __name__=='__main__':
    main()

