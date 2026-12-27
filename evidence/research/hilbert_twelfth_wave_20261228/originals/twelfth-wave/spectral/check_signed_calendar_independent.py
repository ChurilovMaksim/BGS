if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product, combinations
from fractions import Fraction as Q
from math import comb, prod
import numpy as np


def count_runs():
    total=0
    for m in range(2,13):
        keys=set();byk={}
        for path in product((0,1),repeat=m):
            if sum(path) in (0,m):continue
            entries=tuple(t for t in range(m) if path[t]==1 and path[(t-1)%m]==0)
            lengths=[]
            for i in entries:
                h=1
                while path[(i+h)%m]==1:h+=1
                lengths.append(h)
            assert all(h>0 for h in lengths) and sum(lengths)==sum(path)
            key=entries,tuple(lengths);assert key not in keys;keys.add(key)
            rebuilt=[0]*m
            for i,h in zip(entries,lengths):
                for j in range(h):assert rebuilt[(i+j)%m]==0;rebuilt[(i+j)%m]=1
            assert tuple(rebuilt)==path
            k=len(entries);byk[k]=byk.get(k,0)+1
            total+=1
        assert len(keys)==2**m-2
        for k,num in byk.items():assert num<=comb(m,k)*m**k
    return total


def static(n):
    U=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)/np.sqrt(n)
    Qm=np.kron(U,U.conj());ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
    E=np.zeros((n*n,n-1),complex)
    for k in range(1,n):
        E[np.arange(k)*(n+1),k-1]=1/np.sqrt(k*(k+1));E[k*(n+1),k-1]=-k/np.sqrt(k*(k+1))
    D=Qm[np.ix_(ext,ext)];A=E.conj().T@Qm@E;B=(E.conj().T@Qm)[:,ext];C=(Qm@E)[ext,:]
    return D+C@np.linalg.solve(np.eye(n-1)-A,B)


def finite_polynomial():
    checks=0;worst=0.
    for n in (3,4,5):
        S=static(n);r=4;pi=(1,2,3,0);inv=np.argsort(pi)
        xs=[x for x in product(range(n),repeat=r) if all(x[a]!=x[inv[a]] for a in range(r))];M=len(xs);labels=[(i,j) for i in range(n) for j in range(n) if i!=j];L={x:i for i,x in enumerate(labels)};idx=np.array([[L[(x[a],x[inv[a]])] for a in range(r)] for x in xs]);T=np.ones((M,M),complex)
        for j in range(r):T*=S[idx[:,j,None],idx[None,:,j]]
        y=np.ones(M)/np.sqrt(M);Z=np.zeros((M,M),complex);Z[:,0]=y
        for k in range(1,M):Z[:k,k]=1/np.sqrt(k*(k+1));Z[k,k]=-k/np.sqrt(k*(k+1))
        values,vecs=np.linalg.eig(T);j=np.argmin(abs(values-1));lam=values[j];vr=vecs[:,j];vr/=np.vdot(y,vr)
        vals,vecs=np.linalg.eig(T.conj().T);jj=np.argmin(abs(vals-lam.conjugate()));left=vecs[:,jj];left/=np.vdot(y,left);ell=left.conj()/np.vdot(left,vr)
        if abs(ell@vr-1)>1e-8:continue
        base=np.column_stack([vr,(np.eye(M)-np.outer(vr,ell))@Z[:,1:]])
        if np.linalg.cond(base)>1e6:continue
        bi=np.linalg.inv(base);B0=bi@T@base
        assert abs(bi[0,:]@vr-1)<1e-8 and np.linalg.norm(B0[0,1:])+np.linalg.norm(B0[1:,0])<1e-7
        assert np.max(abs(bi[0,:]-ell))<1e-7
        pairs=[a for a in combinations(range(r),2) if a not in {tuple(sorted((i,inv[i]))) for i in range(r)}]
        masks=[sum((1<<j) for j,(a,b) in enumerate(pairs) if x[a]==x[b]) for x in xs];types=sorted(set(masks));coeff={k:(np.array([j==k for j in masks])[:,None]*T) for k in types};coeffB={k:bi@A@base for k,A in coeff.items()}
        for ks in product(types,repeat=3):
            exact=np.trace(coeff[ks[2]]@coeff[ks[1]]@coeff[ks[0]])
            value=0j;absolute=0.
            for path in product((0,1),repeat=3):
                cut=[slice(0,1),slice(1,M)]
                f=[coeffB[ks[t]][cut[path[(t+1)%3]],cut[path[t]]] for t in range(3)]
                q=np.trace(f[2]@f[1]@f[0]);value+=q;absolute+=abs(q)
            assert abs(exact-value)<1e-7 and abs(exact)<=absolute+1e-7;checks+=1
            worst=max(worst,abs(exact-value))
    assert checks>0
    return checks,worst


def target_tv():
    count=0
    for n in range(4,13):
        for J in range(1,4):
            m=4;probs=[1-Q(J,n)]+[Q(1,n)]*J;assert sum(probs)==1
            arr={x:prod(probs[i] for i in x) for x in product(range(J+1),repeat=m)}
            assert sum(arr.values())==1
            assert sum(v for x,v in arr.items() if all(x))==Q(J,n)**m
            adj=sum(v for x,v in arr.items() if any(x[i] and x[(i+1)%m] for i in range(m)))
            assert adj<=m*Q(J,n)**2;count+=1
    return count

print('independent exact cyclic binary excursion representations:',count_runs())
print('independent coefficientwise slow/center trace decomposition on complex static matrices:',finite_polynomial())
print('exact categorical calendar overlap/adjacency controls:',target_tv())
