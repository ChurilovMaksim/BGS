if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

"""Finite signed partition switch, graph-Schur and folded one-copy calendar tests.
Generic finite matrices probe the algebra, not the native asymptotic gap or mean.
"""
from itertools import product
from math import prod
import numpy as np

rng=np.random.default_rng(20261230)


def partitions(n):
    if n==0:yield ()
    else:
        for p in partitions(n-1):
            yield p+((n-1,),)
            for i in range(len(p)):yield p[:i]+(p[i]+(n-1,),)+p[i+1:]


def eligible(r):
    return [p for p in partitions(2*r) if all(len(B)>=2 and len({i//2 for i in B})==len(B) for B in p)]


def assignment(n,p,distinct):
    r=sum(map(len,p))//2;rows=[]
    for vals in product(range(n),repeat=len(p)):
        if distinct and len(set(vals))!=len(vals):continue
        idx=np.empty(2*r,dtype=int)
        for j,B in enumerate(p):idx[list(B)]=vals[j]
        if any(idx[2*a]==idx[2*a+1] for a in range(r)):continue
        rows.append([i*(n-1)+j-(j>i) for i,j in zip(idx[::2],idx[1::2])])
    return np.array(rows,dtype=int).reshape((-1,r))


def unitary(n,kind):
    if kind=='Fourier':
        x=np.arange(n);return np.exp(2j*np.pi*x[:,None]*x[None,:]/n)/np.sqrt(n)
    Q,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    diag=np.diag(R);return Q*(diag/abs(diag)).conj()


def exterior(U):
    n=len(U);L=np.kron(U,U.conj());ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
    # exact centered splitting with orthonormal diagonal difference basis
    E=np.zeros((n*n,n-1),complex)
    for k in range(1,n):
        for i in range(k):E[i*n+i,k-1]=1/np.sqrt(k*(k+1))
        E[k*n+k,k-1]=-k/np.sqrt(k*(k+1))
    D=L[np.ix_(ext,ext)];A=E.conj().T@L@E;B=(E.conj().T@L)[:,ext];C=(L@E)[ext,:]
    S=D+C@np.linalg.solve(np.eye(n-1)-A,B)
    assert np.linalg.norm(S.conj().T@S-np.eye(len(D)))<1e-10
    return D,S


def transfer(M,output,input):
    if not len(output) or not len(input):return np.zeros((len(output),len(input)),complex)
    ans=np.ones((len(output),len(input)),complex)
    for a in range(output.shape[1]):ans*=M[output[:,a,None],input[None,:,a]]
    return ans


def op(A):return np.linalg.norm(A,2) if A.size else 0.


def strict_refinement(p,q):
    return p!=q and all(any(set(B)<=set(C) for C in p) for B in q)


def finite_switch_controls():
    check=refine=multi=distinct_count=0;worst=0.;schur_worst=0.;saved=None
    for n,r,kind in [(3,2,'Fourier'),(3,3,'Fourier'),(4,3,'Haar'),(5,3,'Fourier'),(3,4,'Haar'),(2,5,'Haar')]:
        U=unitary(n,kind);D,S=exterior(U);P=abs(U)**2;p=float(P.max());delta=max(np.linalg.norm(S-D,axis=0).max(),np.linalg.norm(S-D,axis=1).max());ps=eligible(r)
        ids=list(product(range(len(ps)),repeat=2)) if len(ps)<=12 else [(int(rng.integers(len(ps))),int(rng.integers(len(ps)))) for _ in range(280)]+[(i,i) for i in rng.choice(len(ps),20,replace=False)]
        for distinct in (False,True):
            ar=[assignment(n,pi,distinct) for pi in ps]
            for i,j in ids:
                x,y=ar[i],ar[j];KD=transfer(D,y,x);KS=transfer(S,y,x);err=KS-KD
                if err.size:
                    rs=np.sum(abs(err),axis=1).max();cs=np.sum(abs(err),axis=0).max()
                    assert max(rs,cs)<=r*delta+3e-12
                    if delta:schur_worst=max(schur_worst,max(rs,cs)/(r*delta))
                assert op(err)<=r*delta+3e-12
                if i!=j:
                    z=op(KD);assert z<=np.sqrt(p)+3e-12;worst=max(worst,z/np.sqrt(p));check+=1
                    if strict_refinement(ps[i],ps[j]) or strict_refinement(ps[j],ps[i]):refine+=1
                elif max(map(len,ps[i]))>=3:
                    assert op(KD)<=np.sqrt(p)+3e-12;multi+=1
                if distinct:distinct_count+=1
        if (n,r,kind)==(3,3,'Fourier'):saved=(n,r,D,S,ps)
    assert refine>0 and multi>0
    print('signed bare switches:',check,'strict-refinement directions:',refine,'high-multiplicity constant tests:',multi,'distinct projection tests:',distinct_count,'; max norm/sqrt(p)=',worst,'Schur row/column bound ratio=',schur_worst)
    return saved


def graph_controls():
    count=0;worst=0.
    for r in range(2,6):
        ps=eligible(r)
        for _ in range(120):
            p=ps[int(rng.integers(len(ps)))];n=int(rng.integers(2,5));v=[next(j for j,B in enumerate(p) if i in B) for i in range(2*r)]
            mat=[rng.integers(0,7,(n,n)) for _ in range(r)]
            val=sum(prod(int(mat[a][x[v[2*a]],x[v[2*a+1]]]) for a in range(r)) for x in product(range(n),repeat=len(p)))
            cap=prod(sum(int(x)**2 for x in M.ravel()) for M in mat)
            assert val*val<=cap
            if cap:worst=max(worst,val*val/cap)
            # Independently construct the select-two-endpoint sup majorant.
            keep={i for B in p for i in sorted(B)[:2]};reduced=[]
            for a,M in enumerate(mat):
                i,j=2*a,2*a+1
                if i in keep and j in keep:reduced.append((M,(v[i],v[j])))
                elif i in keep:reduced.append((M.max(axis=1),(v[i],)))
                elif j in keep:reduced.append((M.max(axis=0),(v[j],)))
                else:reduced.append((np.array(M.max()),()))
            major=sum(prod(int(M[tuple(x[i] for i in idx)]) for M,idx in reduced) for x in product(range(n),repeat=len(p)))
            reduced_cap=prod(sum(int(x)**2 for x in M.ravel()) for M,_ in reduced)
            assert val<=major and major*major<=reduced_cap<=cap;count+=1
    print('exact integer non-singleton graph-Schur sum/sup controls:',count,'; max squared ratio=',worst)


def kron_all(xs):
    out=np.array([[1]],complex)
    for X in xs:out=np.kron(out,X)
    return out


def historical(saved):
    n,r,D,S,ps=saved;R=len(S);dim=R**r;V=kron_all([S]*r);per=np.zeros((dim,dim))
    for x in product(range(R),repeat=r):
        a=np.ravel_multi_index(x,(R,)*r);b=np.ravel_multi_index((x[-1],)+x[:-1],(R,)*r);per[b,a]=1
    rows=[assignment(n,p,True) for p in ps];valid=[i for i,x in enumerate(rows) if len(x)]
    count=0
    for d in (2,3):
        for trial in range(12):
            choices=rng.choice(valid,d);parts=[rows[i] for i in choices];seams=[int(x) for x in rng.integers(0,3,size=r)]
            projected=V.copy()
            for h,idx in enumerate(parts):
                if h:projected=V@projected
                mask=np.zeros(dim,bool);mask[np.ravel_multi_index(idx.T,(R,)*r)]=1;projected[~mask,:]=0
            B=kron_all([np.linalg.matrix_power(S,s) for s in seams]);tensor=np.trace(per@B@projected)
            explicit=0j
            for data in product(*parts):
                F=np.eye(R,dtype=complex)
                for a in range(r):
                    A=np.eye(R,dtype=complex)
                    for row in data:
                        tmp=S@A;A=np.zeros_like(A);A[row[a],:]=tmp[row[a],:]
                    F=np.linalg.matrix_power(S,seams[a])@A@F
                explicit+=np.trace(F)
            assert abs(explicit-tensor)<1e-10;count+=1
    print('actual one-copy chronological tensor identity with unequal seams and open calendars:',count)


def boundary_countercontrols():
    # Real orthogonal flat U has U^{circ2}=P and no signed same-sign gap.
    U=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],float)/2
    D,S=exterior(U);assert np.max(abs(U)**2)==.25
    assert abs(op(U**2)-1)<1e-12 and abs(op(S**2)-1)<1e-12
    # Opposite-sign transpose pairing: exact adjoint symmetry of static S.
    n=4;labels=[(i,j) for i in range(n) for j in range(n) if i!=j];swap=[labels.index((j,i)) for i,j in labels]
    assert np.max(abs(S[np.ix_(swap,swap)]-S.conj()))<1e-12
    # A switched monitor can have norm 1 if input singleton variables are allowed.
    Q=unitary(3,'Fourier');L=np.kron(Q,Q.conj());out=[i*3+i for i in range(3)]
    assert abs(op(L[out,:])-1)<1e-12 and np.sqrt(np.max(abs(Q)**2))<.6
    print('countercontrols: flat real same-sign gap fails; singleton switch has norm 1; balanced transpose stays protected')

saved=finite_switch_controls();graph_controls();historical(saved);boundary_countercontrols()
