if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product, permutations, combinations
from fractions import Fraction
from collections import Counter
import numpy as np
rng=np.random.default_rng(20261230)


def balance_assign(n,pi,distinct=False):
    r=len(pi);inv=np.argsort(pi);xs=[x for x in product(range(n),repeat=r) if all(x[a]!=x[inv[a]] for a in range(r)) and (not distinct or len(set(x))==r)]
    labels=[(i,j) for i in range(n) for j in range(n) if i!=j];L={x:i for i,x in enumerate(labels)}
    return xs,np.array([[L[(x[a],x[inv[a]])] for a in range(r)] for x in xs],dtype=int).reshape((-1,r))


def reflection(pi):
    r=len(pi);p=[None]*r
    for a in range(r):
        if p[a] is not None:continue
        cyc=[a];b=pi[a]
        while b!=a:cyc.append(b);b=pi[b]
        for k,b in enumerate(cyc):p[b]=cyc[-k%len(cyc)]
    return p


def combinatorial():
    red=anti=polys=0
    for r in range(2,6):
        for pi in permutations(range(r)):
            if any(a==pi[a] for a in range(r)):continue
            for n in (3,4,5):
                for distinct in (False,True):
                    xs,ys=balance_assign(n,pi,distinct);M=len(xs);L=n*(n-1)
                    if not M:continue
                    for a in range(r):
                        assert len({tuple(np.delete(y,a)) for y in ys})==M
                        count=Counter(ys[:,a]);assert len(count)==L and len(set(count.values()))==1
                        red+=1
                    inv=np.argsort(pi);sig=reflection(pi);si=np.argsort(sig)
                    assert all(inv[si[inv[a]]]==si[a] for a in range(r))
                    xset=set(xs);assert all(tuple(x[inv[si[a]]] for a in range(r)) in xset for x in xs);anti+=1
                    if not distinct:
                        G={tuple(sorted((a,inv[a]))) for a in range(r)};pairs=[z for z in combinations(range(r),2) if z not in G]
                        assert len(pairs)==r*(r-1)//2-r+sum(pi[pi[a]]==a for a in range(r))//2
                        for a,b in pairs:
                            mass=Fraction(sum(x[a]==x[b] for x in xs),M)
                            assert mass>=0 and abs(mass-Fraction(1,n))<=Fraction(r*r,n*n)
                            polys+=1
    return red,anti,polys


def static(U):
    n=len(U);Q=np.kron(U,U.conj());ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
    E=np.zeros((n*n,n-1),complex)
    for k in range(1,n):
        E[np.arange(k)*(n+1),k-1]=1/np.sqrt(k*(k+1));E[k*(n+1),k-1]=-k/np.sqrt(k*(k+1))
    D=Q[np.ix_(ext,ext)];A=E.conj().T@Q@E;B=(E.conj().T@Q)[:,ext];C=(Q@E)[ext,:]
    S=D+C@np.linalg.solve(np.eye(n-1)-A,B);assert np.linalg.norm(S.conj().T@S-np.eye(len(D)))<1e-10
    return S,D


def kernel(S,x):
    T=np.ones((len(x),len(x)),complex)
    for j in range(x.shape[1]):T*=S[x[:,j,None],x[None,:,j]]
    return T


def finite_schur():
    tries=probes=0
    for n in (3,4,5):
        U=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)/np.sqrt(n)
        phases=np.exp(2j*np.pi*rng.random(n));U=phases[:,None]*U
        S,D=static(U);P=abs(U)**2
        for pi in [(1,2,0),(1,2,3,0),(1,0,3,2)]:
            r=len(pi);xs,ys=balance_assign(n,pi);T=kernel(S,ys);G=kernel(D,ys);M=len(T)
            if not M:continue
            y=np.ones(M)/np.sqrt(M);a=y@T@y;assert abs(a.imag)<1e-12
            # Exact cycle-reflection antiunitary coordinate permutation.
            sig=reflection(pi);inv=np.argsort(pi);si=np.argsort(sig);where={x:i for i,x in enumerate(xs)}
            s=[where[tuple(x[inv[si[j]]] for j in range(r))] for x in xs]
            assert np.max(abs(T[np.ix_(s,s)]-T.conj()))<1e-10
            # The designated vector's reduced-density rank bound is combinatorially checked above.
            # Independently test exact F mark and projection plus scalar Schur algebra.
            Gedge={tuple(sorted((i,inv[i]))) for i in range(r)};pairs=[z for z in combinations(range(r),2) if z not in Gedge]
            Fr=np.ones(M,complex)
            for k,(i,j) in enumerate(pairs):Fr*=np.array([(.2+.3j if k%2 else -.4+.2j) if x[i]==x[j] else 1 for x in xs])
            TF=Fr[:,None]*T
            if pairs:
                total=sum(Fr[i]*T[i,j]*Fr[j]*T[j,i] for i,j in product(range(M),repeat=2))
                assert abs(total-np.trace(TF@TF))<1e-9
                keep=[i for i,x in enumerate(xs) if len(set(x))==r]
                en=np.zeros(M);en[keep]=1;TE=en[:,None]*T;Tsub=T[np.ix_(keep,keep)]
                assert abs(np.trace(TE@TE)-np.trace(Tsub@Tsub))<1e-9;probes+=1
            # Schur exact eigenvalue with explicit centered orthonormal basis.
            Y=np.zeros((M,M),complex);Y[:,0]=y
            for k in range(1,M):Y[:k,k]=1/np.sqrt(k*(k+1));Y[k,k]=-k/np.sqrt(k*(k+1))
            Bt=Y.conj().T@T@Y
            assert abs(Bt[0,0]-a)<1e-12
            # At any fixed |z|>1 check determinant-free Schur scalar equivalence.
            z=1.5+.2j;B=Bt[1:,1:];v=Bt[1:,0];c=Bt[0,1:];g=Bt[0,0]+c@np.linalg.solve(z*np.eye(M-1)-B,v)
            res=(np.linalg.solve(z*np.eye(M)-Bt,np.eye(M)[:,0]))[0]
            assert abs(res*(z-g)-1)<1e-10;tries+=1
    return tries,probes

print('independent exact reduced-density/matching antiunitary/collision count tests:',combinatorial())
print('independent complex static Schur and marked trace compression controls:',finite_schur())
