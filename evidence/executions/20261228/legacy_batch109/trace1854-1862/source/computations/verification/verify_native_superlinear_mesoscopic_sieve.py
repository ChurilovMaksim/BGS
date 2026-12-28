#!/usr/bin/env python3
"""Finite controls for positive mixed cells, disjoint colors and a true Choi-tight sieve.
Gaussian computations are finite Weyl models; they do not prove the native nonlinear estimates.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import permutations, product
from math import pi
import numpy as np

def tr(a): return np.trace(a)/len(a)
def hsn(a): return np.linalg.norm(a,'fro')/np.sqrt(len(a))
def same(a,b,t=2e-10): assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < t
def wlib(n):
    v=np.arange(n);X=np.roll(np.eye(n,dtype=complex),1,axis=0);Z=np.diag(np.exp(2j*pi*v/n))
    return {(p,q):np.linalg.matrix_power(X,p)@np.linalg.matrix_power(Z,q) for p,q in product(range(n),repeat=2)}
def gauss(n):
    t=np.arange(n);v=sum(np.exp(-pi*(t+j*n)**2/n) for j in range(-2,3));return v/np.linalg.norm(v)

for n in (7,11,17):
    lib=wlib(n); psi=gauss(n); frame={idx:u@psi for idx,u in lib.items()}
    dots={idx:np.outer(x,x.conj()) for idx,x in frame.items()}; n2=n*n
    def aw(f):
        return sum(f(*idx)*z for idx,z in dots.items())/n
    same(aw(lambda p,q:1),np.eye(n))
    # A finite character is exactly on one Weyl line, with no smooth-mode proviso.
    for a,b in [(0,0),(1,0),(n//2,2),(n-1,n-2)]:
        C=aw(lambda p,q:np.exp(2j*pi*(a*p+b*q)/n))
        coeff=[tr(u.conj().T@C) for u in lib.values()]
        assert sum(abs(c)>2e-10 for c in coeff)<=1
        same(sum(c*u for c,u in zip(coeff,lib.values())),C)
        assert np.linalg.norm(C,2)<1+2e-10
    def weight(p,q):
        r2=min(p%n,(-p)%n)**2+min(q%n,(-q)%n)**2
        return max(0.,1-r2/(.24*n)**2)**2
    A=aw(weight);Ap=aw(lambda p,q:weight(p-2,q-1));unit=lib[2,1]
    same(unit@A@unit.conj().T,Ap);same(tr(A),tr(Ap));same(hsn(A),hsn(Ap))
    ev=np.linalg.eigvalsh(A);assert ev[0]>-1e-10 and ev[-1]<1+1e-10 and 0<tr(A@A).real<=tr(A).real
    assert .08<hsn(A)<.35
print("PASS normalized Gaussian positive mask frame/trace/norm and exact finite-character Weyl lines")

# Two nearly orthogonal independent subspaces; addition-map polar gives
# exactly orthogonal physical blocks without assuming the initial marks commute.
rng=np.random.default_rng(20261227);n=18;k=3;r=3
u,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
ranges=[]
for i in range(k):
    z=u[:,i*r:(i+1)*r]+.0007*(rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)))
    q,_=np.linalg.qr(z);ranges.append(q)
L=np.hstack(ranges);G=L.conj().T@L;evals,V=np.linalg.eigh(G)
Lp=L@(V@np.diag(evals**(-.5))@V.conj().T);same(Lp.conj().T@Lp,np.eye(k*r))
J=[];ops=[]
for i,q in enumerate(ranges):
    M=Lp[:,i*r:(i+1)*r]; proj=M@M.conj().T
    assert np.linalg.norm(proj-q@q.conj().T,2)<.035
    J.append(proj)
    C=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));C=(C+C.conj().T)/2
    H=proj@C@proj;A=H-tr(H)*proj/tr(proj)
    same(tr(A),0);same(proj@A@proj,A);ops.append(A/hsn(A))
for i,j in permutations(range(k),2):same(J[i]@J[j],np.zeros((n,n)))
def cycprod(p):
    seen=set();total=1+0j
    for i in range(len(p)):
        if i in seen:continue
        X=np.eye(n,dtype=complex);j=i
        while j not in seen:
            seen.add(j);X=X@ops[j];j=p[j]
        total*=np.trace(X)
    return total
for p in permutations(range(k)):same(cycprod(p),0,t=3e-8)
print("PASS exact three-color physical supports after polar, trace correction, and all six Haar permutation pairings")

# Actual finite Weyl twirl is a perfect one-design. Check the marginal
# Hilbert budget on a product and on a coherent sum in one outgoing support.
n=7;lib=wlib(n);V=list(lib.values());J=np.diag([1.,1.,0,0,0,0,0]);I=np.eye(n*n)
K=np.kron(J,np.eye(n));X0=rng.normal(size=(n*n,n*n))+1j*rng.normal(size=(n*n,n*n))
for t in (0.,.04,.2):
    X=K@X0+t*(I-K)@X0;X=X/np.linalg.norm(X,'fro')
    eta=np.linalg.norm((I-K)@X,'fro')**2
    values=[];occ=[];defects=[]
    for W in V:
        W2=np.kron(W,W);Y=W2@X@W2.conj().T
        values.append(abs(np.vdot(X,Y)));occ.append(np.linalg.norm(K@Y,'fro')**2);defects.append(np.linalg.norm(Y-X,'fro')**2)
    same(np.mean(occ),2/n);assert np.mean(values)<=np.sqrt(2/n)+np.sqrt(eta)+1e-10
    assert np.mean(defects)>=2-2*np.sqrt(2/n)-2*np.sqrt(eta)-1e-10

# Negative control: Haar completeness does not follow from one-design if
# the requisite sparse outgoing support bound is removed. Weyl products
# acquire cancelling phases. Subtract the actual span of identity and swap.
A=lib[1,2];Y=np.kron(A,A.conj().T);S=np.eye(n*n).reshape(n,n,n,n).transpose(0,1,3,2).reshape(n*n,n*n)
V2=np.column_stack([I.ravel(),S.ravel()]);y=Y.ravel()
y=y-V2@np.linalg.lstsq(V2,y,rcond=None)[0];X=y.reshape(n*n,n*n);X=X/np.linalg.norm(X)
same(np.vdot(I,X),0);same(np.vdot(S,X),0)
for W in V:
    M=np.kron(W,W);same(M@X@M.conj().T,X)
print("PASS same-W full two-copy Choi occupancy lower, nonzero outside-mass control, and complementary one-design vs Haar counterexample")
