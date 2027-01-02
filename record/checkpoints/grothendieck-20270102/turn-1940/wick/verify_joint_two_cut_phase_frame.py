import json,numpy as np
rng=np.random.default_rng(20270102);cnt={};err={}
def chk(k,e,tol=1e-10):
    cnt[k]=cnt.get(k,0)+1;err[k]=max(err.get(k,0),float(e));assert e<=tol,(k,e,tol)
def random_unit(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(z)[0]
for n in [3,5]:
    U=random_unit(n);B=U+.03/n**2*random_unit(n)
    P,Q=random_unit(n),random_unit(n);eps=.02/n**2
    E=lambda X:X+eps*P@X@Q
    dual=lambda X:X+eps*Q@X@P
    S=np.zeros((n*n,n*n),complex)
    for i in range(n):
        for j in range(n):S[j*n+i,i*n+j]=1
    I=np.eye(n)
    dual2=lambda X:X+eps*(np.kron(Q,I)@X@np.kron(P,I)+np.kron(I,Q)@X@np.kron(I,P))+eps**2*np.kron(Q,Q)@X@np.kron(P,P)
    for m,d in [(n,2*n),(2*n,3*n)]:
        A=np.linalg.matrix_power(B,m);C=np.linalg.matrix_power(B,d)
        K0=np.kron(A,C)@S
        K=dual2(K0);source=np.kron(dual(A),dual(C))
        for _ in range(10):
            Y1=random_unit(n);Y2=random_unit(n)
            chk('joint_trace',abs(np.trace(np.kron(Y1,Y2)@K)-np.trace(E(Y1)@A@E(Y2)@C)))
        chk('tensor_HS_bound',max(0,np.linalg.norm(K-K0,'fro')-(2*eps+eps**2)*np.linalg.norm(K0,'fro')))
        chk('real_band_pair',abs(np.vdot(np.kron(A,C),K0)-np.trace((A.conj().T@A)@(C.conj().T@C))))
        chk('frame_pair_error',max(0,abs(np.vdot(source,K)-np.vdot(np.kron(A,C),K0))-np.linalg.norm(source-np.kron(A,C),'fro')*np.linalg.norm(K,'fro')-np.linalg.norm(np.kron(A,C),'fro')*np.linalg.norm(K-K0,'fro')))
    # Exact raw finite symbol HS-isometry (two copies): phase multiplication conjugates it.
    # raw q midpoint inverse mod n, p Fourier dual; single grid map from matrix entries to symbols.
    L=n*n;F=np.zeros((L,L),complex);inv2=pow(2,-1,n)
    for j in range(n):
      for k in range(n):
        q=((j+k)*inv2)%n
        for p in range(n):F[q*n+p,j*n+k]=np.exp(-2j*np.pi*(j-k)*p/n)/np.sqrt(n)
    chk('single_symbol_unitary',np.linalg.norm(F.conj().T@F-np.eye(L),'fro'))
    FF=np.kron(F,F)
    chi=np.exp(1j*rng.uniform(-np.pi,np.pi,L*L));M=FF.conj().T@(chi[:,None]*FF)
    chk('phase_twist_unitary',np.linalg.norm(M.conj().T@M-np.eye(L*L),'fro'))
    # Product of two independent orthonormal bases per state is a redundant tight cross frame.
    V=np.concatenate([I,random_unit(n)],axis=1)
    G=np.stack([np.outer(V[:,a],V[:,b].conj()).reshape(-1) for a in range(2*n) for b in range(2*n)],axis=1)
    chk('single_cross_frame',np.linalg.norm(G@G.conj().T-4*np.eye(L),'fro'))
    gram=np.kron(G@G.conj().T,G@G.conj().T)
    chk('twisted_cross_frame',np.linalg.norm(M@gram@M.conj().T-16*np.eye(L*L),'fro'),1e-8)
print(json.dumps({'counts':cnt,'max_error':err},sort_keys=True))
