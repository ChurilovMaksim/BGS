"""Finite bridge, dimension-tail and spectator checks for general TRACE-2055."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from math import comb
import numpy as np


def omega(a,b):
    return sum(a[i]*b[i+1]-a[i+1]*b[i] for i in range(0,len(a),2))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def bridge():
    checked=twostep=0
    for d in (1,2,3,4):
        D=2*d
        a=(1,)+(0,)*(D-1)
        basis=[tuple(int(i==j) for i in range(D)) for j in range(D)]
        for v in product((-1,0,1),repeat=D):
            if not any(v) or v==a:
                continue
            if omega(a,v):
                assert omega(a,sub(v,a))!=0
            else:
                e=next(e for e in basis if omega(a,e))
                f=next(f for f in basis if omega(f,v))
                candidates=[e,f,plus(e,f)]
                h=next(h for h in candidates if omega(a,h) and omega(h,v))
                assert omega(a,sub(h,a)) and omega(h,sub(v,h))
                assert sum(abs(x) for x in h)<=2
                twostep+=1
            checked+=1
    return checked,twostep


def lattice_counts():
    count=0
    for d in range(1,9):
        D=2*d
        # Exact difference of cubes and binomial bound in max norm.
        for r in range(1,101):
            count0=(2*r+1)**D-(2*r-1)**D
            expanded=2*sum(comb(D,j)*(2*r)**(D-j) for j in range(1,D+1,2))
            assert count0==expanded
            assert count0<=2*D*(3*r)**(D-1)
            count+=1
    return count


def spectator():
    checked=0
    for n in (3,5,7):
        S=np.roll(np.eye(n),1,axis=0)
        Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
        A=S+S.conj().T+.2*(Z+Z.conj().T)
        a,v=np.linalg.eigh(A)
        kick=(v*np.exp(.133j*n*a))@v.conj().T
        K=np.kron(kick,np.eye(n))
        # An integral symplectic permutation swaps the two planes.
        M=np.zeros((n*n,n*n),complex)
        for i,j in product(range(n),repeat=2):
            M[j*n+i,i*n+j]=1.
        U=K@M
        for p,q in ((1,0),(0,1),(1,1)):
            w=np.linalg.matrix_power(S,p)@np.linalg.matrix_power(Z,q)
            target=np.kron(np.eye(n),w)
            source=M.conj().T@target@M
            assert abs(np.trace(source))<1e-12
            assert np.max(abs(U@source@U.conj().T-target))<1e-13
            assert abs(np.linalg.norm(source)-n)<1e-13
            checked+=1
    return checked


def main():
    print("Exact bridge construction; total, two-hyperplane steps:",bridge())
    print("Dimension-dependent lattice-tail shell counts:",lattice_counts())
    print("Spectator exact character unit singular directions with mixing cat:",spectator())


if __name__=="__main__":
    main()
