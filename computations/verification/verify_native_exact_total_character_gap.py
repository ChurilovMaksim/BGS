"""Finite exact grid aliases and independent native exact-character block diagnostics.

Moderate algebraic physical kick strengths are used only to resolve the
numerical block matrix. No finite-dimensional numerical observation at such
strength is taken as proof of the literal fixed-coupling asymptotic gap.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from math import isqrt
import numpy as np
from scipy.linalg import expm


def alias():
    checks=0
    for N in (3,5,9,15,21,41,77):
        p=4*N+1
        while any(p%d==0 for d in range(2,isqrt(p)+1)):p+=4*N
        e=next(g for g in range(2,p) if pow(g,N,p)==1 and
               all(pow(g,d,p)!=1 for d in range(1,N) if N%d==0))
        v=lambda a:pow(e,a%N,p)
        q=pow(N,-1,p)
        targets=range(-(N-1)//2,(N-1)//2+1)
        for w in targets:
            for k in (-9,-5,-2,-1,1,2,5,9):
                assert 2*abs(w+N*k)>=N*abs(k)
            for l in range(-2*N,2*N+1):
                got=q*sum(v((l-w)*j) for j in range(N))%p
                assert got==int((l-w)%N==0)
                checks+=1
        for w in ((0,0),((N-1)//2, -(N-1)//2)):
            support=((0,0,3),(1,-1,5),(w[0],w[1],-2),
                     (w[0]+N,w[1]-N,7),(w[0]-2*N,w[1],11))
            discrete=sum(c*sum(v((a-w[0])*i+(b-w[1])*j)
                               for i,j in product(range(N),repeat=2))
                         for a,b,c in support)*q*q%p
            exact=sum(c for a,b,c in support if (a-w[0])%N==0 and (b-w[1])%N==0)%p
            assert discrete==exact
    print(f"PASS {checks} exact root-of-unity one-dimensional grid alias cases, both-axis wrapped polynomial checks.")


def norm(A):return np.linalg.norm(A,2)


def native_blocks(N):
    x=np.arange(N); half=pow(2,-1,N);i8=pow(8,-1,N)
    e=lambda z:np.exp(2j*np.pi*(z%N)/N)
    r=lambda y:(1-e(7*y).real)*(1+e(y).real)
    A=np.diag(e(7*x).real+r(x)/10+r(x)*e(x).imag/100-.1).astype(complex)
    forward=(-3-4j)*r(x+half)/1000
    A[x,(x+1)%N]=forward;A[(x+1)%N,x]=forward.conjugate()
    M=e(-i8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(N)
    U=expm(1j*3.1*A)@M
    labels=tuple(product(range(N),repeat=2));idx={k:i for i,k in enumerate(labels)};D=N*N
    def w(k):
        a,b=k
        V=np.zeros((N,N),complex);V[x,(x+a)%N]=e(b*(x+half*a))
        return V
    W=np.array([w(k) for k in labels])
    Y=np.array([U@v@U.conj().T for v in W])
    S=W.reshape(D,D).conj()@Y.reshape(D,D).T/N
    assert norm(S.conj().T@S-np.eye(D))<1e-10
    # In r=2, all total labels including composites have exact rank N².
    def comp(k,w):return ((w[0]-k[0])%N,(w[1]-k[1])%N)
    pairs=lambda w:np.array([idx[comp(k,w)] for k in labels])
    def block(w,v):return S*S[np.ix_(pairs(v),pairs(w))]
    # I⊗I and the physical swap have low/no invented chart coefficients.
    z=idx[0,0]
    eye=np.zeros(D);eye[z]=1
    swap=np.ones(D)/N
    P=np.column_stack([eye,swap])
    Q,_=np.linalg.qr(P,mode='complete')
    I=Q[:,:2];C=Q[:,2:]
    B00=block((0,0),(0,0))
    assert norm(B00@I-I)<1e-10
    assert norm(I.conj().T@B00@C)<1e-10
    compnorm=norm(C.conj().T@B00@C)
    assert compnorm<1-1e-10
    worst=0.
    for source,target in (((1,0),(0,0)),((0,0),(1,1)),((1,1),(2,0)),
                          ((N-1,2),(N-1,2)),((1,0),(3%N,4%N))):
        B=block(source,target)
        worst=max(worst,norm(B))
        # Verify directly on one basis factor that this is the compressed
        # coefficient of the *actual* tensor U, not a rowwise Markov matrix.
        k=labels[(N+4)%D];l=labels[(N+2)%D]
        kr=comp(k,source);lr=comp(l,target)
        direct=np.trace(w(l).conj().T@U@w(k)@U.conj().T)*np.trace(w(lr).conj().T@U@w(kr)@U.conj().T)/N**2
        assert abs(B[idx[l],idx[k]]-direct)<1e-11
    assert worst<1-1e-10
    # Averaged two-projector loss lower bound on an actual finite space.
    Q0=np.diag([int(k==(0,0)) for k in labels]).astype(complex)
    E=S.conj().T@np.diag([int(k==(1,0)) for k in labels])@S
    T=(Q0+E)/2
    assert abs(norm(T)-(1+norm(Q0@E))/2)<1e-11
    print(f"PASS N={N}: exact r=2 raw transfer, zero-block physical permutation span, complement norm={compnorm:.8f}, sampled nonzero block norm<={worst:.8f}.")


def main():
    alias()
    for N in (5,9,11):native_blocks(N)
    # Counterexample to summing exact block norm bounds without phases.
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    assert np.max(abs(H))<1 and abs(norm(H)-1)<1e-14
    print("PASS coherent broad block counterexample; no inference to wide-aperture norm.")
    print("Scope: finite kernels and moderate native strength only, not a proof of BGS.")


if __name__=="__main__":
    main()
