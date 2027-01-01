"""Finite actual-matrix controls for the frozen-field and logical-current arguments."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as R
import itertools,json
import numpy as np
rng=np.random.default_rng(11639871)
ct={}
def count(k,n=1): ct[k]=ct.get(k,0)+n
def rand(n,m):return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def U(n,m=None):return np.linalg.qr(rand(n,n if m is None else m))[0]
def star(A):return A.conj().T
def herm(A):return (A+star(A))/2
def sq(A):
    v,B=np.linalg.eigh(herm(A))
    assert min(v)>-2e-8
    return (B*(np.sqrt(np.maximum(0,v))))@star(B)
def den(n):
    A=rand(n,n);A=A@star(A);return A/np.trace(A).real
def pos(A):return min(np.linalg.eigvalsh(herm(A)))>-2e-8
def povm(n,m):
    L=U(n*m,n).reshape(m,n,n)
    return [star(k)@k for k in L]
def born(st,A):return np.trace(st@A).real
def normT(A):return np.linalg.svd(A,compute_uv=False).sum()
def basisproj(V):return [np.outer(V[:,j],np.conj(V[:,j])) for j in range(V.shape[1])]
# Exact random uniform-threshold coarea at arbitrary atoms including both endpoints.
def identdiff(U,V,L,H):return max(R(0),min(H,max(U,V))-max(L,min(U,V)))
for L in (R(-2,3),R(1,1000)):
    H=L+R(1,7)
    for u,v in itertools.product([L+R(j,31) for j in range(-10,16)]+[H],repeat=2):
        ell=identdiff(u,v,L,H)
        assert 0<=ell<=min(H-L,abs(u-v))
        count('exact_common_threshold_coarea')
# Independent native-like comparison fields at different, frozen local states.
for n in (2,3,4,5):
    idx=np.arange(n);I=np.eye(n)
    for _ in range(10):
        st=den(n*n);marg=np.trace(st.reshape(n,n,n,n),axis1=1,axis2=3)
        sh=sq(marg);phys=U(n);P=basisproj(phys);F=povm(n,4)
        src=U(n)
        Xi=src@np.diag(np.arange(n)*1.3)@star(src)
        assert max(np.linalg.norm(Xi@a-a@Xi) for a in F)>1e-4
        rho_b=np.array([born(marg,p) for p in P])
        assert sum((np.sqrt(rho_b)-1/np.sqrt(n))**2)<=np.linalg.norm(sh-I/np.sqrt(n))**2+1e-10
        J=np.array([[born(st,np.kron(p,f)) for f in F] for p in P])
        # independent alternative experiment: spectral X_i rather than the above POVM, never sampled jointly
        J2=np.array([[born(st,np.kron(p,g)) for g in basisproj(src)] for p in P])
        V=rng.normal(size=n)
        A=phys@np.diag(V)@star(phys)
        for J0 in (J,J2):
            assert np.allclose(J0.sum(axis=1),rho_b)
            G=(J0/J0.sum(axis=0))@J0.T
            assert np.allclose(G.sum(1),rho_b) and pos(G)
            count('alternative_quantum_channel_positive_posteriors')
        m=(V@J)/J.sum(0)
        B=sum(mo*e for mo,e in zip(m,F)); cap=sum(mo*mo*e for mo,e in zip(m,F))
        assert pos(cap-B@B)
        err=born(st,(np.kron(A,I)-np.kron(I,B))@(np.kron(A,I)-np.kron(I,B)))
        classic=np.sum(J*(V[:,None]-m[None,:])**2)
        assert err<=classic+1e-10
        count('noncommuting_source_POVM_Kadison_controls')
# Real Choi-purified rank r frames. Physical measured system H1.H2, active complementary stack K.
for n,d,j,r in ((2,2,2,2),(2,3,3,4),(3,2,3,5),(3,3,2,7)):
    N=n*d;jI=np.eye(j);I=np.eye(N*j); Ir=np.eye(r)
    for rep in range(8):
        F=U(N*j,r);psi=F.reshape(-1)/np.sqrt(r)  # physical-first, then logical Choi basis
        V=U(n); e=V@np.diag(rng.uniform(size=n))@star(V);q=V@np.diag((np.diag(star(V)@e@V).real>=.5).astype(float))@star(V)
        h=U(n);J=h@np.diag(rng.uniform(-1.5,2,n))@star(h); H=np.linalg.norm(J,2)
        O=np.kron(np.kron(e@J,np.eye(d)),jI);Oq=np.kron(np.kron(q@J,np.eye(d)),jI)
        VQ=np.kron(np.kron(q-e,np.eye(d)),jI)
        aa,bb=povm(n,3),povm(d,4)
        P=[np.kron(np.kron(a,b),jI) for a in aa for b in bb]
        T=[star(F)@O@p@F for p in P]
        assert np.allclose(sum(T),star(F)@O@F)
        assert max(np.linalg.norm(z-star(z)) for z in T)>1e-6 # genuine nonnormal/nonselfadjoint current
        energy=sum(np.linalg.norm(z)**2/r for z in T)
        quad=0.
        for phase in (1,1j):
            Lplus=[star(F)@(I+phase*O/H)@p@star(I+phase*O/H)@F/4 for p in P]
            Lmin=[star(F)@(I-phase*O/H)@p@star(I-phase*O/H)@F/4 for p in P]
            for L in (Lplus,Lmin):assert pos(Ir-sum(L)) and all(pos(z) for z in L)
            for p,z,s,t in zip(P,T,Lplus,Lmin):
                assert np.allclose(s-t,herm(phase*z)/H)
                chir=psi.conj()@np.kron(O@p,s.T)@psi
                assert abs(chir-np.trace(s@z)/r)<1e-11
                count('passive_phased_Choi_polarizations')
            quad+=sum(np.trace(herm(phase*z)@herm(phase*z)).real/r for z in T)
        assert abs(quad-energy)<1e-11
        DT=[star(F)@(Oq-O)@p@F for p in P]
        cap=H*H*star(F)@VQ@VQ@F
        assert pos(cap-sum(u@star(u) for u in DT))
        count('operator_sharp_square_sum_caps')
        # Naimark joint contraction for incompatible, active or passive effects, including complex signs.
        bc0=povm(j,12);B=[np.kron(np.eye(N),b) for b in bc0]
        S=[np.kron(np.eye(N),sq(b)) for b in bc0]
        phases=np.exp(2j*np.pi*rng.random(12))
        Z=sum(z*p@b for z,p,b in zip(phases,P,B))
        assert np.linalg.norm(Z,2)<=1+1e-12
        G=np.kron(np.kron(U(n),U(d)),U(j))
        full=np.kron(G,Ir)
        base=np.linalg.norm((full-np.eye(len(psi)))@psi)
        sumLoss=0; D=0
        for L in S:
            fL=np.kron(L,Ir);xi=fL@psi
            loss=np.linalg.norm((full-np.eye(len(psi)))@xi)**2
            D+=np.linalg.norm((full@fL-fL@full)@psi)**2
            sumLoss+=loss
        assert sumLoss<=2*base**2+2*D+1e-10
        count('active_physical_disturbance_and_coherent_Naimark')
# Opposite extreme: same collision with arbitrary logical dimension, and exact rational budgets.
for r in (1,2,19,80):
 for cells in (2,7,23,41):
    A=np.eye(r)/cells
    assert abs(cells*np.linalg.norm(A)**2/r-1/cells)<1e-12
    count('rank_inverse_negative_controls')
assert R(4,5)-R(1,10)-2*R(1,3)==R(1,30)
assert R(1,4)-R(1,16)==R(3,16)
assert R(1,10**6)-2*R(1,10**8)>0
assert R(308,1000)+R(1,16)-R(1,4)>R(12,100)
print(json.dumps(dict(status='PASS',counts=ct),sort_keys=True,indent=2))
