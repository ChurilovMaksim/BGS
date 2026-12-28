"""Finite exact circle preimages and actual same-weight scalar-pair stripping."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
import numpy as np


def dist(t):
    x=t-t.numerator//t.denominator
    return min(x,1-x)


def circle_preimages():
    cases=0
    for K in (3,5,9,15,41,81,123,1681):
        for a in (-82,-41,-6,-2,2,6,41,82):
            for m in range(31):
                t=F(m,31);u=t/a
                j=(K*u+F(1,2)).numerator//(K*u+F(1,2)).denominator
                assert dist(a*F(j,K)-t)<=F(abs(a),2*K)
                cases+=1
    print(f"PASS {cases} exact continuous-circle time preimages rounded on nonunit signed weight grids.")


def strip(n):
    k=n;a,b=-n,2
    z=np.exp(2j*np.pi*np.arange(n)/n)
    rng=np.random.default_rng(n)
    U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    D_B=np.diag([1,np.exp(2j*np.pi/n)]); V_B=np.diag([1,np.exp(.37j)])
    assert np.max(abs(D_B@V_B-V_B@D_B))<1e-14
    pair=lambda M:np.kron(M,M.conj())
    D0=pair(np.diag(z**a));D1=pair(np.diag(z**b));Q0=pair(U)
    Dlow=np.kron(D1,D_B);Qlow=np.kron(Q0,V_B)
    Dfull=np.kron(D0,Dlow);Qfull=np.kron(Q0,Qlow)
    J=np.kron(np.eye(n).reshape(-1,1)/np.sqrt(n),np.eye(n*n*2))
    assert np.linalg.norm(J.conj().T@J-np.eye(n*n*2))<1e-12
    assert np.max(abs(Dfull@J-J@Dlow))<1e-12
    assert np.max(abs(Qfull@J-J@Qlow))<1e-12
    for c in range(k):
        Plow=sum(np.exp(-2j*np.pi*c*t/k)*np.linalg.matrix_power(Dlow,t) for t in range(k))/k
        Pfull=sum(np.exp(-2j*np.pi*c*t/k)*np.linalg.matrix_power(Dfull,t) for t in range(k))/k
        assert np.max(abs(Pfull@J-J@Plow))<1e-12
    print(f"PASS N={n}: signed nonunit weight {a}, arbitrary separate spectator, actual affine character intertwining for all residues.")


if __name__=="__main__":
    circle_preimages()
    strip(3);strip(5)
    print("Scope: finite grid and scalar insertion algebra; analytic gap uses the mixed-state chord theorem.")
