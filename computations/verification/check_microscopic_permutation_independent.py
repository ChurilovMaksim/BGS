if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import permutations, product
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(20261230)


def static(U):
    n=len(U);Q=np.kron(U,U.conj());ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
    E=np.zeros((n*n,n-1),complex)
    for k in range(1,n):
        E[np.arange(k)*(n+1),k-1]=1/np.sqrt(k*(k+1));E[k*(n+1),k-1]=-k/np.sqrt(k*(k+1))
    D=Q[np.ix_(ext,ext)];A=E.conj().T@Q@E;B=(E.conj().T@Q)[:,ext];C=(Q@E)[ext,:]
    S=D+C@np.linalg.solve(np.eye(n-1)-A,B);assert np.linalg.norm(S.conj().T@S-np.eye(len(D)))<1e-10
    return ext,D,S


def finite_graph():
    checks=folds=0
    for n in (3,4):
        U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));W=np.kron(U,U);P=abs(U)**2
        ext,D,S=static(U);r=len(ext);kron=np.kron(S,S);swap=np.zeros((r*r,r*r))
        for i,j in product(range(r),repeat=2):swap[j*r+i,i*r+j]=1
        delta=max(np.linalg.norm(S-D,axis=0).max(),np.linalg.norm(S-D,axis=1).max())
        for si in permutations(range(n)):
            si=np.array(si);g=np.arange(n)*n+si;T=U*U[np.ix_(si,si)]
            assert np.max(abs(W[np.ix_(g,g)]-T))<1e-13
            assert np.max(abs((U.conj().T)*U.conj().T[np.ix_(si,si)]-T.conj().T))<1e-13
            Pm=0.5*(P+P[np.ix_(si,si)]);assert np.all(abs(T)<=Pm+1e-14)
            centers=np.eye(n)-np.ones((n,n))/n
            assert np.linalg.norm(centers@Pm@centers,2)<=np.linalg.norm(centers@P@centers,2)+1e-12
            perm=[ext.index(int(si[p//n]*n+si[p%n])) for p in ext];H=S*S[np.ix_(perm,perm)];HD=D*D[np.ix_(perm,perm)]
            assert np.max(abs(np.kron(T,T.conj())[np.ix_(ext,ext)]-HD))<1e-12
            err=H-HD;assert max(np.sum(abs(err),axis=0).max(),np.sum(abs(err),axis=1).max())<=2*delta+1e-12
            idx=np.arange(r)*r+np.array(perm);assert np.max(abs(kron[np.ix_(idx,idx)]-H))<1e-12;checks+=1
            if n==3:
                for d in (1,2,3):
                    # exact chronological graph tensor flattened, with free seams both sides.
                    K=kron.copy();mask=np.zeros(r*r,bool);mask[idx]=1;K[~mask,:]=0
                    A=np.linalg.matrix_power(K,d);F=np.kron(np.linalg.matrix_power(S,2),S)
                    observed=np.trace(swap@F@A);want=0j
                    for w in product(range(r),repeat=d):
                        blocks=[]
                        for wt in (w,tuple(perm[p] for p in w)):
                            B=np.eye(r,dtype=complex)
                            for i in wt:
                                C=S@B;B=np.zeros_like(B);B[i]=C[i]
                            blocks.append(B)
                        want+=np.trace(S@blocks[1]@np.linalg.matrix_power(S,2)@blocks[0])
                    assert abs(observed-want)<1e-10;folds+=1
    return checks,folds


def sorted_wrap():
    count=0;worst=0
    for n in range(2,31):
        for k in range(12):
            a=sorted(F(int(x),97) for x in rng.integers(-100,101,size=n));diam=a[-1]-a[0]
            for h in range(-n-2,n+3):
                b=sum(abs(a[(i+h)%n]-a[i]) for i in range(n));assert b<=2*abs(h)*diam;count+=1
                if h and diam:worst=max(worst,b/(2*abs(h)*diam))
    return count,float(worst)


def tightness_flow():
    count=0
    for n in (5,13,31):
        for trial in range(60):
            E=np.sort(rng.normal(size=n));s1=rng.permutation(n);s2=rng.permutation(n);inv=np.argsort(s1);rel=s2[inv]
            a=n*abs(E[s1]-E);b=n*abs(E[s2]-E);c=n*abs(E[rel]-E)
            assert np.array_equal(c[s1],n*abs(E[s2]-E[s1]))
            for R in (.01,.1,1.,10.):
                assert np.sum(c>2*R)<=np.sum(a>R)+np.sum(b>R)
                x=rng.random(n);x/=x.sum();ss=.001
                err=np.sum(x*abs(np.exp(1j*ss*n*(E-E[s1]))-1)**2)
                assert err<=ss**2*R**2+4*np.sum(x[a>R])+1e-12;count+=1
    return count

print('independent nonidentity graph/transpose/compressed correction identities and chronological seam folds:',finite_graph())
print('exact rational sorted cyclic wrap tests:',sorted_wrap())
print('relative permutation tail and small-time weighted phase bounds:',tightness_flow())
