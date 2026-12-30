#!/usr/bin/env python3
"""Finite constituent tests of simultaneous temporal bond synthesis, rectangular
MPS maps, exterior determinant, fidelity tail, and doubled signed law."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations
from functools import reduce
import json, math
import numpy as np
import sympy as sp
rng=np.random.default_rng(944618)

def adj(a):return a.conj().T

def cmat(n,m):return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def unitary(n):return np.linalg.qr(cmat(n,n))[0]
def hs2(a):return np.linalg.norm(a,'fro')**2

def unitary_basis(n,real=False):
    if real:
        assert n==2
        return [np.eye(2,dtype=int),np.array([[0,1],[1,0]]),np.diag([1,-1]),np.array([[0,-1],[1,0]])]
    Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));X=np.roll(np.eye(n,dtype=complex),1,axis=0)
    return [np.linalg.matrix_power(X,i)@np.linalg.matrix_power(Z,j) for i in range(n) for j in range(n)]

def kron_all(xs):return reduce(np.kron,xs,np.ones((1,1),complex))

def multiply_tensor(M,K):
    paths=np.array(list(product(range(M),repeat=K+1)),dtype=int)
    slots=np.array([paths[:,j+1]*M+paths[:,j] for j in range(K)]).T
    out=np.zeros((M*M,(M*M)**K),int);cols=np.ravel_multi_index(tuple(slots.T),(M*M,)*K)
    out[paths[:,-1]*M+paths[:,0],cols]=1;return out

def lower_x(M,caps,W,real=False):
    D=math.prod(caps);K=len(caps)+1;basis=unitary_basis(M,real)
    paths=[];wmat=[]
    out=np.zeros((M*M)**K,dtype=int if real else complex)
    for ids in product(*(range(d) for d in caps)):
        mats=[np.eye(M,dtype=int)] + [basis[z] for z in ids] + [W]
        factors=[b@adj(a) for a,b in zip(mats,mats[1:])]
        z=reduce(np.kron,[f.reshape(-1) for f in factors])
        if not real:z/=M**(K/2)
        out+=z;paths.append(z)
        B=reduce(lambda x,y:y@x,factors)
        if real:assert np.array_equal(B,W)
        else:assert np.linalg.norm(B-W)<1e-10
    C=np.stack(paths)
    if real:assert np.array_equal(C@C.T,np.eye(D,dtype=int)*M**K)
    else:assert np.linalg.norm(C@adj(C)-np.eye(D))<1e-9
    for j,d in enumerate(caps,1):assert np.linalg.matrix_rank(out.reshape((M*M)**j,-1),tol=1e-9)<=d
    return out,D

def exact_virtual():
    cases=paths=0
    W=np.array([[0,1],[-1,0]],int);M=2
    for K in range(1,5):
        mult=multiply_tensor(M,K)
        for caps in product(range(1,5),repeat=K-1):
            x,D=lower_x(M,caps,W,True)
            assert np.array_equal(mult@x,D*W.reshape(-1));assert int(x@x)==D*M**K
            cases+=1;paths+=D
    return cases,paths

def wedge(A,m):
    rr=list(combinations(range(A.rows),m));cc=list(combinations(range(A.cols),m))
    return sp.Matrix([[A.extract(r,c).det() for c in cc] for r in rr])

def compound():
    exact=0
    for n in (2,3):
        for _ in range(10):
            a,b,c=n,n+1,n+2
            A=sp.Matrix(b,a,[int(x) for x in rng.integers(-3,4,size=b*a)])
            B=sp.Matrix(c,b,[int(x) for x in rng.integers(-3,4,size=c*b)])
            assert wedge(B*A,n)==wedge(B,n)*wedge(A,n);exact+=1
    return exact

def random_frames(M,K,eta):
    Vs=[];Ts=[];dims=[]
    for j in range(K):
        h=M*M+1;dims.append(h);Q=np.linalg.qr(cmat(h,M*M))[0];R=unitary(M*M)
        lam=(1+eta*rng.uniform(-1,1,size=M*M))/M;J=(R*lam)@adj(R);V=(R*np.sqrt(lam))@adj(R)@adj(Q)
        Vs.append(V);Ts.append(adj(V)@np.linalg.inv(J))
    return Vs,Ts,dims

def left_gauge(c,dims):
    K=len(dims);lastprefix=np.ones((1,1),complex);coeffs=[];r=[]
    for j,h in enumerate(dims,1):
        prefix=c.reshape(math.prod(dims[:j]),-1)
        if j==K:Q=prefix;rank=1
        else:
            u,s,v=np.linalg.svd(prefix,full_matrices=False);rank=np.count_nonzero(s>1e-10);Q=u[:,:rank]
        basis=np.kron(lastprefix,np.eye(h));A=(adj(basis)@Q).reshape(lastprefix.shape[1],h,rank)
        assert np.linalg.norm(basis@A.reshape(-1,rank)-Q)<1e-9
        assert np.linalg.norm(adj(A.reshape(-1,rank))@A.reshape(-1,rank)-np.eye(rank))<1e-9
        coeffs.append(A);r.append(rank);lastprefix=Q
    return coeffs,r

def upper_and_lower():
    lower=det=approx=hsbudget=0;worst=0.
    for M,K in ((2,2),(2,3),(2,4),(3,2),(3,3),(4,2)):
        eta=1e-3;V,F,dims=random_frames(M,K,eta);Mmul=multiply_tensor(M,K)
        TT=kron_all(F);VV=Mmul@kron_all(V);W=unitary(M)
        for caps in [tuple(1 for _ in range(K-1)),tuple(M*M for _ in range(K-1))]+[tuple(int(x) for x in rng.integers(1,M*M+1,size=K-1)) for t in range(7)]:
            x,D=lower_x(M,caps,W);c=TT@x;c/=np.linalg.norm(c);B=(VV@c).reshape(M,M)
            p=hs2(B)/M;assert np.linalg.norm(B-np.trace(adj(W)@B)/M*W)<1e-10
            assert (1-eta)**K*D/M**(2*K)-1e-13<=p<=(1+eta)**K*D/M**(2*K)+1e-13
            for j,d in enumerate(caps,1):assert np.linalg.matrix_rank(c.reshape(math.prod(dims[:j]),-1),tol=1e-9)<=d
            lower+=1
        # Arbitrary random exact MPS, reconstructed by canonical prefix gauges.
        for _ in range(12):
            caps=[1]+[int(x) for x in rng.integers(1,min(4,M*M)+1,size=K-1)]+[1]
            A=[cmat(caps[j]*dims[j],caps[j+1]).reshape(caps[j],dims[j],caps[j+1]) for j in range(K)]
            c=A[0][0]
            for T in A[1:]:c=np.tensordot(c,T,axes=(-1,0))
            c=c.reshape(-1);c/=np.linalg.norm(c)
            As,r=left_gauge(c,dims);G=[];prev=1
            for j,T in enumerate(As):
                out=np.zeros((M*r[j],M*prev),complex)
                for b in range(r[j]):
                    for a in range(prev):out[b*M:(b+1)*M,a*M:(a+1)*M]=(V[j]@T[a,:,b]).reshape(M,M)
                assert hs2(out)<=(1+eta)*r[j]/M+1e-10
                G.append(out);prev=r[j];hsbudget+=1
            B=reduce(lambda a,b:b@a,G);assert np.linalg.norm(B.reshape(-1)-VV@c)<1e-9
            pdet=abs(np.linalg.det(B))**(2/M);bound=(1+eta)**K*math.prod(r[:-1])/M**(2*K)
            assert pdet<=bound+1e-12;det+=1
            # Numerical robust exterior inequalities for every m≤M; check
            # the specific tail argument whenever its fidelity regime holds.
            s=np.linalg.svd(B,compute_uv=False);p=hs2(B)/M;f=s.sum()**2/(M*hs2(B))
            for m in range(1,M+1):
                assert np.prod(s[:m])<=math.prod((hs2(g)/m)**(m/2) for g in G)+1e-10
                if m<=f*M/4:
                    assert s[m-1]>=.5*np.sqrt(f*p)-1e-12
                    assert p<=4/f*math.prod((1+eta)*d/(M*m) for d in r)+1e-12;approx+=1
    # Larger dimensions directly test robust tail step, independent of frame
    # materialization and without assuming exact unitary output.
    for M in (9,17,31,63):
        for _ in range(60):
            K=3;d=[1,2,3,1];G=[cmat(M*d[j+1],M*d[j])/(M*np.sqrt(d[j])) for j in range(K)]
            B=G[-1]@G[-2]@G[0];s=np.linalg.svd(B,compute_uv=False);p=hs2(B)/M;f=s.sum()**2/(M*hs2(B));m=int(f*M/4)
            if m:
                assert s[m-1]>=.5*np.sqrt(f*p)-1e-12
                assert p<=4/f*math.prod(hs2(g)/m for g in G)+1e-10;approx+=1
    return lower,det,approx,hsbudget

def doubled():
    # Two synthetic local frames, doubled through the exact tensor of conjugate
    # frames, physical doubled target W⊗bar W, arbitrary operator bond caps.
    n=2;M=n*n;K=2;eta=.001;V,F,_=random_frames(n,K,eta);W=unitary(n)
    # Reshuffling maps vec(A)⊗vec(B) to vec(A⊗B).
    perm=np.arange(M*M).reshape(n,n,n,n).transpose(0,2,1,3).reshape(-1)
    P=np.eye(M*M)[perm]
    V2=[P@np.kron(v,v.conj()) for v in V];F2=[np.kron(f,f.conj())@P.T for f in F]
    VV=multiply_tensor(M,K)@kron_all(V2);FF=kron_all(F2);T=np.kron(W,W.conj());cases=0
    for d in (1,2,4,7,11,16):
        x,D=lower_x(M,(d,),T);c=FF@x;out=VV@c;scale=np.trace(adj(T)@out.reshape(M,M))/M
        c/=scale
        assert np.linalg.norm(VV@c-T.reshape(-1))<1e-10
        h=V2[0].shape[1];assert np.linalg.matrix_rank(c.reshape(h,-1),tol=1e-8)<=d
        cost=np.linalg.norm(c);assert (1+eta)**(-2)*n**4/np.sqrt(d)-1e-9<=cost<=(1-eta)**(-2)*n**4/np.sqrt(d)+1e-9;cases+=1
    return cases

def literal_pin_virtual_paths():
    import mpmath as mp
    mp.mp.dps=112;tol=mp.mpf('1e-93');cases=0
    for n in (3,5,7):
        A=mp.matrix(n);M=mp.matrix(n);tau=mp.mpf('1e-80');i=mp.j;pi=mp.pi
        def r(q):return (1-mp.cos(14*pi*q))*(1+mp.cos(2*pi*q))
        for a in range(n):
            q=mp.mpf(a)/n
            A[a,a]=mp.cos(14*pi*q)+r(q)/10+r(q)*mp.sin(2*pi*q)/100-mp.mpf('.1')
            for k in (-1,1):A[a,(a+k)%n]=r(q+mp.mpf(k)/(2*n)+mp.mpf('.5'))*(-3-4*i*k)/1000
            for b in range(n):M[a,b]=mp.exp(2*pi*i*((-pow(8,-1,n)*(3*a*a-2*a*b+3*b*b))%n)/n)/mp.sqrt(n)
        U=mp.expm(i*tau*n*A)*M;W=U**(n+1)
        assert mp.norm(U-M)>tau and mp.norm(W.H*W-mp.eye(n))<tol
        ws=[]
        for q,p in ((0,0),(1,0),(0,1),(1,1)):
            Z=mp.matrix(n)
            for j in range(n):Z[(j+q)%n,j]=mp.exp(2*pi*i*p*j/n)
            ws.append(Z)
        for a,b,c in product(range(4),repeat=3):
            pref=[mp.eye(n),ws[a],ws[b],ws[c],W];ops=[v*u.H for u,v in zip(pref,pref[1:])];B=mp.eye(n)
            for op in ops:B=op*B
            assert mp.norm(B-W)<tol;cases+=1
    return cases

if __name__=='__main__':
    a,b=exact_virtual();c=compound();d,e,f,g=upper_and_lower();h=doubled(); i=literal_pin_virtual_paths()
    print(json.dumps({'status':'PASS','exact_virtual_bond_lists':a,'exact_orthogonal_unitary_paths':b,
        'exact_rectangular_exterior_compositions':c,'complex_sharp_lower_bond_checks':d,
        'complex_arbitrary_mps_upper_checks':e,'robust_tail_and_wedge_checks':f,'canonical_rectangular_hs_budgets':g,
        'complex_doubled_operator_bond_cost_checks':h,'literal_pin_high_precision_paths':i,'scope':'finite algebra, synthetic frames, literal high-precision pin path targets; no native WKB or unmarked BGS extrapolation'},indent=2,sort_keys=True))
