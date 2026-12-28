"""Finite arithmetic and exact matrix norm guards for source 63cacd30; not transfer spectrum simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import math
import numpy as np

rng=np.random.default_rng(413241)
count=0
for n in range(2,81):
    N=41**n
    for p in range(1,n):
        a,b=41**p,41**(n-p)
        det=1-Q(1,N*N);u=Q(1,a);v=Q(1,b)
        A=(u-v/N)/det;B=(v-u/N)/det
        assert A+B/N==u and A/N+B==v
        assert 1-A*u-B*v==(1-u*u)*(1-v*v)/det
        assert (1-Q(1,41**2))**2<=1-A*u-B*v<=1
        count+=1

# Direct ordinary matrix-space projection with actual unitary chart changes.
# Full and partial swaps are constructed independently from tensor basis permutations.
cases=0;residue=0
for a,b in [(2,2),(2,3),(3,3),(3,4),(4,5)]:
    N=a*b;n=N*N
    f=np.array([j*N+i for i in range(N) for j in range(N)])
    s=np.array([((j//b)*b+(i%b))*N+((i//b)*b+(j%b)) for i in range(N) for j in range(N)])
    I=np.eye(n);F=I[f];S=I[s]
    gram=np.array([[1,1/N],[1/N,1]])
    proj=lambda X: np.linalg.solve(gram,np.array([np.trace(X)/n,np.sum(F.T*X)/n]))
    norm=lambda X: np.linalg.norm(X)/math.sqrt(n)
    c=proj(S);G=S-c[0]*I-c[1]*F;den=norm(G);G=G/den
    assert abs(den**2-(1-a**-2)*(1-b**-2)/(1-N**-2))<=1e-14
    assert np.linalg.norm(proj(G))<1e-13
    for _ in range(5):
        def haar():
            X=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));return np.linalg.qr(X)[0]
        J=haar();J2=np.kron(J,J);S2=J2@S@J2.conj().T;G2=J2@G@J2.conj().T
        assert np.max(abs(proj(S2)-c))<1e-13 and np.max(abs(proj(G2)))<1e-13
        Es=[];Ws=[]
        for k in range(5):
            W=haar();U=np.kron(W,W);Ws.append(U)
            DS=U@S2@U.conj().T-S2;DG=U@G2@U.conj().T-G2
            assert norm(DG*den-DS)<1e-12
            Es.append(norm(DG));cases+=1
        base=np.linalg.norm(Es)/math.sqrt(len(Es));
        R=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));cR=proj(R);R-=cR[0]*I+cR[1]*F;R/=norm(R)
        phase=np.exp(1j*rng.uniform(-np.pi,np.pi));epsilon=.04*base
        X=phase*G2+epsilon*R;X/=norm(X)
        err=norm(X-phase*G2);assert err<=base/4
        e=np.sqrt(np.mean([norm(U@X@U.conj().T-X)**2 for U in Ws]));assert e+2*err>=base-1e-12 and e>=base/2-1e-12
        residue+=1

# Finite weighted mass-to-measure argument (separate arbitrary normalized h profiles).
weighted=0
for _ in range(270):
    n=int(rng.integers(10,500));h=rng.uniform(size=n);h=h/math.sqrt(np.mean(h*h));selected=rng.uniform(size=n)<rng.uniform()
    mass=np.mean(selected*h*h);meas=np.mean(selected);flat=np.mean((h-1)**2)
    assert np.mean(selected&(h>=.5))<=4*mass+1e-14
    assert np.mean(h<.5)<=4*flat+1e-14
    assert meas<=4*mass+4*flat+1e-14
    assert abs(flat-2*(1-np.mean(h)))<1e-14
    weighted+=1
print('PASS exact 41-adic complementary projection/Gram fixtures',count,'direct charted conjugation',cases,'triangle energy controls',residue,'weighted/Haar conversion',weighted)
print('Finite projection and measure guards only; actual eigen-section covariance imported exactly from TRACE1290.')
