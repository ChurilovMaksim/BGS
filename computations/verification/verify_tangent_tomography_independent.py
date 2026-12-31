"""Finite algebraic controls; no native shear or asymptotic sampling proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise RuntimeError('assertions required')
import itertools,json
import numpy as np
rng=np.random.default_rng(746822)
out={'random_sign_state_variance':0,'spectral_ramp_variance':0,'binary_state_commutator':0,
     'complex_covariance_decomposition':0,'exact_weyl_twirled_complex_cross':0,'pure_tangent_gram_samples':0,
     'rank_one_port_identity':0,'sample_rank_obstruction':0,'one_design_adverse_controls':0}
def adj(a):return a.conj().T
def U(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    p=np.diag(r);return q*p/np.abs(p)
def H(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    a=(a+adj(a))/2;return a-np.trace(a)/n*np.eye(n)
def density(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));g=z@adj(z);return g/np.trace(g)
def var(g,A):return (np.trace(g@adj(A)@A).real-abs(np.trace(g@A))**2)
def herm_square(a):return np.vdot(a,a).real
def P(n,r):
    a=U(n)[:,:r];return a@adj(a)
def weyl(n):
    for k,j in itertools.product(range(n),repeat=2):
        yield np.roll(np.diag(np.exp(2j*np.pi*k*np.arange(n)/n)),j,axis=0)
for n in range(2,10):
    for _ in range(40):
        A=H(n);B=H(n);g=density(n);Z=A+1j*B
        assert abs(var(g,Z)-var(g,A)-var(g,B)-np.trace(g@((1j)*(A@B-B@A))).real)<1e-10
        out['complex_covariance_decomposition']+=1
        # exact sign sum conditional on draws; not the author's fourth moment.
        draws=[U(n) for _ in range(min(n,5))];xs=[d@A@adj(d) for d in draws]
        m=len(xs);a0=sum(var(g,a) for a in xs)/m
        a1=np.mean([var(g,sum(s*a for s,a in zip(sig,xs))/np.sqrt(m)) for sig in itertools.product([-1,1],repeat=m)])
        assert abs(a0-a1)<1e-10
        out['random_sign_state_variance']+=1
        e,Q=np.linalg.eigh(A);cut=np.clip((e-.1)/.4,0,1);f=(Q*cut)@adj(Q)
        assert var(g,f)<=var(g,A)/(.4**2)+1e-10
        out['spectral_ramp_variance']+=1
        p=P(n,rng.integers(1,n));q=P(n,rng.integers(1,n));c=p@q-q@p
        assert np.trace(g@adj(c)@c).real<=2*(var(g,p)+var(g,q))+1e-10
        out['binary_state_commutator']+=1
        v=U(n)[:,0];rho=np.outer(v,v.conj())
        assert abs(herm_square(A@rho-rho@A)/n-2*var(rho,A)/n)<1e-10
        out['rank_one_port_identity']+=1
        if _<10:
            xx=1j*(A@B-B@A)
            av=np.mean([adj(w)@xx@w for w in weyl(n)],axis=0)
            assert np.linalg.norm(av)<1e-10
            out['exact_weyl_twirled_complex_cross']+=1
    # Pure response dictionary as a linear operator on the full complex matrix
    # space, independent coordinate Gram vs direct action; scalar removed by QR.
    v=U(n)[:,0];rho=np.outer(v,v.conj());J=np.eye(n)-rho
    flat=np.eye(n*n)-np.outer(np.eye(n).ravel(),np.eye(n).ravel())/n
    _,b=np.linalg.eigh(flat);B=b[:,1:]*np.sqrt(n)
    gs=[]
    for i in range(8*n):
        w=U(n);columns=np.stack([J@adj(w)@B[:,j].reshape(n,n)@w@v for j in range(n*n-1)],axis=1)
        X=adj(columns)@columns;gs.append(X)
        assert np.linalg.eigvalsh(X).max()<=n+1e-10
        zz=rng.normal(size=n*n-1)+1j*rng.normal(size=n*n-1)
        T=(B@zz).reshape(n,n)
        assert abs(herm_square(columns@zz)-var(rho,adj(w)@T@w))<1e-9
        out['pure_tangent_gram_samples']+=1
    G=sum(gs[:n])
    assert np.linalg.matrix_rank(G,tol=1e-8)<=n*(n-1)<n*n-1
    out['sample_rank_obstruction']+=1
    v=np.eye(n)[:,0];r0=np.outer(v,v.conj());T=np.diag(np.arange(n)-(n-1)/2)
    assert max(abs(var(r0,adj(w)@T@w)) for w in weyl(n))<1e-10
    out['one_design_adverse_controls']+=1
print(json.dumps({'scope':'finite algebra and adverse Weyl comparator only; native shear not numerical',**out,'status':'PASS'},indent=2))
