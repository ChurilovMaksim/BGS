"""Independent finite commutator/splitting and exponent guards, not native asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(20261227)
I=np.eye(2)
def random_unitary():
    z=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));a,b=np.linalg.qr(z);d=np.diag(b);return a@np.diag(d/abs(d))
def site(a,i,k):
    v=np.ones((1,1),complex)
    for j in range(k):v=np.kron(v,a if i==j else I)
    return v
def collective(a,r):return sum(site(a,i,2*r)-site(a.T,r+i,2*r) for i in range(r))
def comm(a,b):return a@b-b@a
def norm(a):return float(np.linalg.norm(a,2))
import itertools
trials=0; ratio=0.; worst=0.
for r in [1,2,3]:
    Cs=[collective(random_unitary(),r) for _ in range(5)]
    for a,b in itertools.product(Cs+[c.conj().T for c in Cs],repeat=2):
        assert norm(a)<=2*r+1e-10 and norm(comm(a,b))<=4*r+1e-10
    for a,b,c,d in [Cs[:4],Cs[1:5],(Cs[0].conj().T,Cs[1],Cs[2],Cs[3].conj().T)]:
        lhs=comm(a@b,c@d); rhs=a@comm(b,c)@d+a@c@comm(b,d)+comm(a,c)@d@b+c@comm(a,d)@b
        err=norm(lhs-rhs);worst=max(worst,err);assert err<1e-9 and norm(lhs)<=64*r**3+1e-9
    # Every generator positive; use arbitrary true product order.
    G=[(c.conj().T@c)*.12+(Cs[(i+2)%5].conj().T@Cs[(i+2)%5])*.31 for i,c in enumerate(Cs)]
    for order in [[0,1],[1,0],[4,2,0],[2,4,0,3,1]]:
        gs=[G[i] for i in order]
        for s in [.015,.12,.43,1.5]:
            mat=np.eye(2**(2*r),dtype=complex)
            for g in gs:mat=mat@expm(-s*g)
            error=norm(mat-expm(-s*sum(gs)))
            bound=s*s/2*sum(norm(comm(gs[i],gs[j])) for i in range(len(gs)) for j in range(i+1,len(gs)))
            assert error<=bound+2e-10
            ratio=max(ratio,error/max(bound,1e-30));trials+=1
assert Q(1,17)<Q(1,16) and Q(1,16)+7*Q(1,17)==Q(129,272)<Q(1,2)
assert -Q(1,10)+Q(6,5)*Q(1,14)==-Q(1,70)
assert 2*Q(1,14)<Q(1,6) and 4*Q(1,14)<Q(1,2)
for gamma,u in [(Q(1,17),Q(1,16)),(Q(1,20),Q(1,10)),(Q(1,100),Q(1,3))]:
    assert 0<gamma<u and u+7*gamma<Q(1,2)
    # Power exponent for H, U, L, with fixed n logarithmic.
    H=Q(1,2)+4*gamma; U=1-u-3*gamma; L=(H+U)/2
    assert H<L<U<1 and 2*gamma-L/5<0 and 8*gamma+1-2*L<0 and 8*gamma-L<0 and u+6*gamma<1
print('PASS: independent collective commutator identity residual',worst,'ordered splitting trials',trials,'max err/bound',ratio,'rational adaptive exponents checked.')
