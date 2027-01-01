"""Finite adverse checks of private ancillary inputs, tape collisions and CP order."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise RuntimeError('assertions required')
import itertools,json,random,math
from fractions import Fraction as F
import numpy as np
rng0=random.Random(6321);rng=np.random.default_rng(31187)
out={'exact_adaptive_restricted_collision_tapes':0,'exact_local_survival_bounds':0,
     'mixed_state_pinch_psd':0,'pure_schmidt_domination':0,'coherent_equality_bell':0,
     'partial_dephasing_positive_order':0,'private_key_marginal_product_adverse':0}
for L in range(1,7):
    for trial in range(12):
        # p = smaller rank fraction; all settings adapted to previous actual
        # records and seeds only, not current seed.
        data={}
        c=F(1,10)
        for j in range(L):
            for z in itertools.product((0,1),repeat=j):
                for w in itertools.product((0,1),repeat=j):
                    p=F(rng0.randint(1,8),16)
                    # one seed may produce deterministic response, the other
                    # has a moderate yes probability. Mean variance ≥ c p.
                    a=[F(rng0.randint(0,8),8),F(rng0.randint(3,5),8)]
                    assert sum(x*(1-x) for x in a)/2>=c*p
                    survival=sum(x*x+(1-x)**2 for x in a)/2
                    assert survival<=1-c*p
                    out['exact_local_survival_bounds']+=1
                    data[z,w]=(p,a)
        collisions=[]
        for W in itertools.product((0,1),repeat=L):
            d={}
            def descend(z,prob,budget):
                if len(z)==L:d[z]=(prob,budget);return
                t=len(z);p,a=data[z,W[:t]];a=a[W[t]]
                descend(z+(0,),prob*(1-a),budget+p)
                descend(z+(1,),prob*a,budget+p)
            descend((),F(1),F(0));assert sum(p for p,b in d.values())==1
            collisions.append(d)
        for K in sorted(set(b for d in collisions for p,b in d.values())):
            csum=sum(sum(p*p for p,b in d.values() if b>=K) for d in collisions)/len(collisions)
            guess=sum(max((p for p,b in d.values() if b>=K),default=F(0)) for d in collisions)/len(collisions)
            assert float(csum)<=math.exp(-float(c*K))+1e-14
            assert float(guess)<=math.sqrt(float(csum))+1e-14
            out['exact_adaptive_restricted_collision_tapes']+=1
def adj(a):return a.conj().T
def psd(a):return np.linalg.eigvalsh((a+adj(a))/2).min()>=-2e-10
for n in range(2,8):
    for m in range(2,6):
        for trial in range(6):
            X=rng.normal(size=(n*m,n*m))+1j*rng.normal(size=(n*m,n*m));s=X@adj(X);s=s/np.trace(s)
            d=np.zeros_like(s)
            for i in range(n):d[i*m:(i+1)*m,i*m:(i+1)*m]=s[i*m:(i+1)*m,i*m:(i+1)*m]
            assert psd(n*d-s) and abs(np.trace(d)-1)<1e-12
            out['mixed_state_pinch_psd']+=1
            k=min(n,m);lam=rng.dirichlet(np.ones(k));v=np.zeros(n*m);v[np.arange(k)*(m+1)]=np.sqrt(lam);r=np.sqrt(lam).sum()**2
            theta=np.zeros_like(s);theta[np.arange(k)*(m+1),np.arange(k)*(m+1)]=np.sqrt(lam)/np.sqrt(r)
            assert psd(r*theta-np.outer(v,v))
            out['pure_schmidt_domination']+=1
for d in range(2,9):
    bell=(np.eye(d)/np.sqrt(d)).ravel()
    for i in range(15):
        u,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        p=u[:,:1+i%(d-1)]@adj(u[:,:1+i%(d-1)]);q=np.eye(d)-p
        assert np.linalg.norm((np.kron(p,p.T)+np.kron(q,q.T))@bell-bell)<1e-11
        assert np.linalg.norm(np.kron(u,u.conj())@bell-bell)<1e-11
        out['coherent_equality_bell']+=1
        z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));x=z@adj(z)
        a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));b=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        incoh=a@x@adj(a)+b@x@adj(b);coh=(a+b)@x@adj(a+b)
        lam=rng.random()
        assert psd((1+lam)*incoh-((1-lam)*incoh+lam*coh))
        out['partial_dephasing_positive_order']+=1
    # A and B encrypted Bell marginal and key B marginal are both products;
    # A with key can restore Bell. This is NOT a valid free local appendage.
    enc=[]
    for j,k in itertools.product(range(d),repeat=2):
        u=np.roll(np.diag(np.exp(2j*np.pi*k*np.arange(d)/d)),j,axis=0)
        v=np.kron(u,np.eye(d))@bell;rho=np.outer(v,v.conj());enc.append(rho)
        marginal=np.trace(rho.reshape(d,d,d,d),axis1=0,axis2=2)
        assert np.allclose(marginal,np.eye(d)/d)
        assert np.linalg.norm(np.kron(adj(u),np.eye(d))@v-bell)<1e-11
    assert np.allclose(np.mean(enc,axis=0),np.eye(d*d)/(d*d))
    out['private_key_marginal_product_adverse']+=1
print(json.dumps({'scope':'finite abstract adversarial controls, not native word randomness','status':'PASS',**out},indent=2))
