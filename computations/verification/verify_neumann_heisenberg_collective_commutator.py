"""Finite audit of collective commutators, positive splitting, and corridor exponents."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')


from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm

def comm(a,b):
    return a@b-b@a

def norm(a):
    return float(np.linalg.norm(a,2))

def collective(a,k):
    total=np.zeros((2**k,2**k),complex)
    for i in range(k):
        total += np.kron(np.kron(np.eye(2**i),a),np.eye(2**(k-i-1)))
    return total

def verify():
    x=np.array([[0,1],[1,0]],complex)
    y=np.array([[0,-1j],[1j,0]],complex)
    z=np.diag([1,-1]).astype(complex)
    rng=np.random.default_rng(20261227)
    for r in (1,2,3):
        q=2*r
        a,b,c,d=(collective(p,q) for p in (x,y,z,x))
        # Integer entries and exact pairwise cancellation of distinct tensor legs.
        assert np.array_equal(comm(a,b),collective(comm(x,y),q))
        assert np.array_equal(comm(a@b,c@d),a@comm(b,c)@d+a@c@comm(b,d)+comm(a,c)@d@b+c@comm(a,d)@b)
        assert norm(comm(a@b,c@d))<=64*r**3+1e-8
        g=(a.conj().T@a+b.conj().T@b)/3
        h=(b.conj().T@b+c.conj().T@c)/5
        for s in (1e-3,0.07,0.7):
            assert norm(expm(-s*g)@expm(-s*h)-expm(-s*(g+h)))<=s*s*norm(comm(g,h))/2+1e-8
    for _ in range(12):
        ops=[]
        for _ in range(5):
            a=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            ops.append(a.conj().T@a)
        for s in (0.001,0.04,0.4):
            product=np.eye(4,dtype=complex)
            for a in ops: product=product@expm(-s*a)
            rhs=s*s*sum(norm(comm(a,b)) for i,a in enumerate(ops) for b in ops[i+1:])/2
            assert norm(product-expm(-s*sum(ops)))<=rhs+1e-9
    gamma,u=F(1,17),F(1,16)
    assert 0<gamma<u and u+7*gamma<F(1,2)
    assert u+5*gamma<F(1,2)
    assert F(6,5)*F(1,14)-F(1,10)==-F(1,70)
    assert 2*F(1,14)<F(1,6)
    assert 4*F(1,14)<F(1,2)
    assert 8*F(1,16)==F(1,2)
    print("PASS: collective exact finite identities, positive noncommutative block splitting, rational exponents")

if __name__=="__main__":
    verify()
