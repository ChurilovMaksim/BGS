#!/usr/bin/env python3
"""Finite constituent checks of temporal multiplication Bell cycles, all cuts,
rank-constrained synthesis and signed pair coefficient costs."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import json, math
import numpy as np
rng=np.random.default_rng(411023)

def adj(a):return a.conj().T

def idcodes(n,K):
    paths=np.array(list(product(range(n),repeat=K+1)),dtype=int)
    slots=np.array([paths[:,j+1]*n+paths[:,j] for j in range(K)]).T
    return paths,slots

def Mmat(n,K):
    paths,slots=idcodes(n,K);M=np.zeros((n*n,(n*n)**K),dtype=int)
    flat=np.ravel_multi_index(tuple(slots.T),(n*n,)*K)
    M[paths[:,-1]*n+paths[:,0],flat]=1
    return M

def cuts(K):
    for bits in product((False,True),repeat=K):
        if bits[0]:continue # complement symmetry
        yield bits

def cutrank(bits):return sum(bits[j]!=bits[(j+1)%len(bits)] for j in range(len(bits)))

def flatten(x,dims,bits):
    L=[j for j in range(len(bits)) if not bits[j]];R=[j for j in range(len(bits)) if bits[j]]
    return x.reshape(dims).transpose(L+R).reshape(math.prod(dims[j] for j in L),math.prod(dims[j] for j in R))

def weave(a,b,idx,n):
    L=[j for j,c in enumerate(idx) if not c];R=[j for j,c in enumerate(idx) if c]
    inv=np.argsort(L+R);return np.outer(a,b).reshape((n*n,)*len(idx)).transpose(inv).reshape(-1)

def error_basis(n,real=False):
    if real:
        assert n==2
        return [np.eye(2,dtype=int),np.array([[0,1],[1,0]]),np.diag([1,-1]),np.array([[0,-1],[1,0]])]
    Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));X=np.roll(np.eye(n,dtype=complex),1,axis=0)
    return [np.linalg.matrix_power(Z,i)@np.linalg.matrix_power(X,j) for i in range(n) for j in range(n)]

def pairs(n,K,bits,W,indices=None,real=False):
    """Independent endpoint-level realization, returning unnormalized paired shore vectors."""
    L=[i for i in range(K) if not bits[i]];R=[i for i in range(K) if bits[i]]
    endpoints=[np.array(list(product(range(n*n),repeat=len(S))),dtype=int).reshape((n*n)**len(S),len(S)) for S in (L,R)]
    coords=[]
    for ss,slot in zip((L,R),endpoints):
        coords.append({vertex:(slot[:,j]//n,slot[:,j]%n) for j,vertex in enumerate(ss)})
    inner_cross=[j for j in range(K-1) if bits[j]!=bits[j+1]]
    bc=bits[0]!=bits[-1]; e=len(inner_cross)+int(bc)
    pair_edge=next(j for j in inner_cross if not bits[j] and bits[j+1]) if bc else None
    cuts_fixed=[j for j in inner_cross if j!=pair_edge]
    basis=error_basis(n,real) if bc else [np.eye(n)]
    assignments=list(product(range(n),repeat=len(cuts_fixed)))
    configs=[(t,a) for t in range(n*n if bc else 1) for a in assignments]
    assert len(configs)==n**e
    if indices is not None:configs=[configs[z] for z in indices]
    dtype=int if real else complex
    for t,assign in configs:
        vals=dict(zip(cuts_fixed,assign));factors=[np.ones(len(ep),dtype=dtype) for ep in endpoints]
        for j in range(K-1):
            c=int(bits[j]);d=int(bits[j+1]);v=coords[c][j][0];u=coords[d][j+1][1]
            if c==d:factors[c]*=(v==u)
            elif j in vals:factors[c]*=(v==vals[j]);factors[d]*=(u==vals[j])
            else:assert j==pair_edge
        if bc:
            # Boundary and the selected opposite-oriented inner edge are paired.
            q0=coords[0][0][1];ql=coords[0][pair_edge][0]
            qK=coords[1][K-1][0];qr=coords[1][pair_edge+1][1]
            factors[0]*=basis[t][ql,q0]
            factors[1]*=(W@adj(basis[t]))[qK,qr]
        else:
            c=int(bits[0]);factors[c]*=W[coords[c][K-1][0],coords[c][0][1]]
        yield factors[0],factors[1]

def exact_cycle():
    exact=orth=schmidt=0;wrong=0
    for K in range(1,7):
        n=2;W=np.array([[0,-1],[1,0]],dtype=int);M=Mmat(n,K);Z=M.T@W.reshape(-1)
        assert int(Z@Z)==n**K
        for bits in cuts(K):
            e=cutrank(bits);bc=bits[0]!=bits[-1];assert e%2==0
            L=[];R=[]
            for a,b in pairs(n,K,bits,W,real=True):
                x=weave(a,b,bits,n);out=(M@x).reshape(n,n)
                multiplier=n**(K-e-int(not bc))
                assert np.array_equal(out,multiplier*W)
                # Product of squared norms (unnormalized) fixes the same normalized multiplier.
                assert int(a@a)*int(b@b)==n**(K-e+2*int(bc))
                L.append(a);R.append(b);exact+=1
            A=np.stack(L);B=np.stack(R)
            for X in (A,B):
                G=X@X.T;assert np.array_equal(G,np.diag(np.diag(G))) and np.min(np.diag(G))>0
                orth+=1
            s=np.linalg.svd(flatten(Z,[n*n]*K,bits),compute_uv=False)
            assert np.count_nonzero(s>1e-8)==n**e and np.allclose(s[:n**e],n**((K-e)/2))
            schmidt+=1
            if bc and e==2:
                # Computationally pinning both boundary endpoints leaves a rank-one external unit.
                mask=np.zeros((n,n),dtype=int);mask[0,0]=1
                assert np.linalg.matrix_rank(mask)<np.linalg.matrix_rank(W);wrong+=1
    return exact,orth,schmidt,wrong

def cmat(n,m):return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def unitary(n):return np.linalg.qr(cmat(n,n))[0]
def psqrt(M):
    w,u=np.linalg.eigh(M);return (u*np.sqrt(w))@adj(u)
def kron_all(xs):
    out=np.ones((1,1),complex)
    for x in xs:out=np.kron(out,x)
    return out

def opFlatten(C,histdims,bits):
    K=len(histdims);perm=[i for j in range(K) for i in (j,j+K)]
    return flatten(C.reshape(histdims+histdims).transpose(perm).reshape(-1),[x*x for x in histdims],bits)

def native_frame_perturbations():
    schmidt=rankprob=paircost=approx=0
    for n,K in ((2,2),(2,3),(2,4),(3,2)):
        M=Mmat(n,K).astype(complex);W=unitary(n);eta=1e-4;Wv=W.reshape(-1)
        Vs=[];Fs=[];histdims=[]
        for j in range(K):
            dim=n*n;h=dim+1;histdims.append(h)
            Q=np.linalg.qr(cmat(h,dim))[0];R=unitary(dim);ev=1+eta*rng.uniform(-1,1,size=dim)
            J=(R*ev)@adj(R)/n;V=psqrt(J)@adj(Q)
            assert np.linalg.norm(V@adj(V)-J)<1e-10
            Vs.append(V);Fs.append(adj(V)@np.linalg.inv(J))
        V=M@kron_all(Vs);F=kron_all(Fs);J=V@adj(V)
        assert np.linalg.eigvalsh(J).min()>1/n*(1-2*eta*K)
        co=adj(V)@np.linalg.solve(J,Wv);assert np.linalg.norm(V@co-Wv)<1e-10
        for bits in cuts(K):
            e=cutrank(bits);Dmax=n**e;sv=np.linalg.svd(flatten(co,histdims,bits),compute_uv=False);s=sv/np.linalg.norm(co)
            assert np.count_nonzero(s>1e-9)==Dmax
            assert np.max(np.abs(s[:Dmax]**2*Dmax-1))<.01
            schmidt+=1
            xs=[]
            for a,b in pairs(n,K,bits,W):
                a/=np.linalg.norm(a);b/=np.linalg.norm(b);x=weave(a,b,bits,n);xs.append(x)
                assert np.linalg.norm(M@x-n**((K-e-2)/2)*Wv)<2e-10
            # Pick arbitrary noninitial rank sets; verify exact synthesis and rank.
            for D in sorted(set([1, min(2,Dmax), (Dmax+1)//2, Dmax])):
                ids=rng.choice(Dmax,D,replace=False);c=F@sum((xs[i] for i in ids),np.zeros_like(xs[0]));c/=np.linalg.norm(c)
                p=(np.linalg.norm(V@c)**2/n);assert np.linalg.norm(V@c-n**((K-e-2)/2)*Wv*D/np.linalg.norm(F@sum((xs[i] for i in ids),np.zeros_like(xs[0]))))<1e-10
                assert np.linalg.matrix_rank(flatten(c,histdims,bits),tol=1e-9)<=D
                assert (1-eta)**K*D/n**(e+2)-1e-12<=p<=(1+eta)**K*D/n**(e+2)+1e-12
                rankprob+=1
            if K>3 or n>2:continue
            # Signed operator pair compression; all D through the integer range.
            fore=F@np.stack(xs).T;t=n**((K-e-2)/2);target=np.outer(Wv,Wv.conj());H=np.outer(co,co.conj());h2=np.linalg.norm(H,'fro')
            for D in sorted(set([1,2,Dmax,(Dmax**2+1)//2,Dmax**2])):
                if D>Dmax**2:continue
                pairs_idx=rng.choice(Dmax**2,D,replace=False)
                C=sum((np.outer(fore[:,z//Dmax],fore[:,z%Dmax].conj()) for z in pairs_idx),np.zeros((V.shape[1],V.shape[1]),complex))/(D*t*t)
                assert np.linalg.norm(V@C@adj(V)-target)<1e-10
                assert abs(np.vdot(H,C)-h2*h2)<1e-9
                assert np.linalg.matrix_rank(opFlatten(C,histdims,bits),tol=1e-8)<=D
                norm=np.linalg.norm(C,'fro');assert norm<=(1-eta)**(-K)*n**(e+2)/np.sqrt(D)+1e-9
                assert norm>=(1-.01)*n**(e+2)/np.sqrt(D)-1e-9;paircost+=1
                # Relative operator approximation witness, not scalar approximation.
                C2=.83*C;assert np.linalg.norm(V@C2@adj(V)-target,2)<.171*n
                assert abs(np.vdot(H,C2)-.83*h2*h2)<1e-9;approx+=1
    return schmidt,rankprob,paircost,approx

def automata():
    cases=0
    for K in range(2,7):
        for S in (1,2,3):
            As=[rng.integers(-2,3,size=(4,S,S)) for _ in range(K)]
            T=[]
            for ids in product(range(4),repeat=K):
                P=np.eye(S,dtype=int)
                for j,i in enumerate(ids):P=As[j][i]@P
                T.append(np.trace(P))
            T=np.array(T)
            for bits in cuts(K):
                e=cutrank(bits);B=flatten(T,[4]*K,bits)
                assert np.linalg.matrix_rank(B,tol=1e-8)<=S**e
                cases+=1
    return cases

def literal_pin_boundary_pair():
    # High-precision native W in exact Bell boundary-pair arithmetic; no
    # claim that these finite algebraic toy frames are the native instrument.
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
        for q,p in product(range(n),repeat=2):
            Z=mp.matrix(n)
            for j in range(n):Z[(j+q)%n,j]=mp.exp(2*pi*i*p*j/n)
            B=W*Z.H
            assert mp.norm(B*Z-W)<tol
            # Explicit two-crossing-link normalized realization.
            Y=mp.matrix(n)
            for a,b in product(range(n),repeat=2):Y[a,b]=sum(B[a,u]*Z[u,b] for u in range(n))/n
            assert mp.norm(Y-W/n)<tol
            assert abs(sum(abs(x)**2 for x in Z)-n)<tol
            assert abs(sum(abs(x)**2 for x in B)-n)<tol
            cases+=1
    return cases

if __name__=='__main__':
    a,b,c,d=exact_cycle();e,f,g,h=native_frame_perturbations();i=automata(); j=literal_pin_boundary_pair()
    print(json.dumps({'status':'PASS','exact_shore_pair_contractions':a,'exact_orthogonality_families':b,
        'bell_cycle_schmidt_cuts':c,'wrong_pin_witnesses':d,'complex_frame_cut_schmidt_laws':e,
        'complex_rank_constrained_probability_checks':f,'complex_signed_pair_cost_checks':g,
        'relative_approximation_checks':h,'finite_state_cut_rank_checks':i,
        'literal_pin_boundary_pair_checks':j,'scope':'exact matrix-unit, numerical finite frame and literal high-precision pin boundary algebra; no WKB or unmarked BGS extrapolation'},indent=2,sort_keys=True))
