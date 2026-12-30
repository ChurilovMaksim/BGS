#!/usr/bin/env python3
"""Finite controls of scalar capacity, signed tensor identity, Gaussian and temporal covariance.
No finite simulation of the actual BGS limit, native Egorov or asymptotic priority."""
if not __debug__:
    raise RuntimeError("Run verifier without -O/-OO or PYTHONOPTIMIZE.")
import itertools, json, math
from collections import Counter
import numpy as np
rng=np.random.default_rng(202612304)
c=Counter()
def check(x,k):
    if not bool(x):raise AssertionError(k)
    c[k]+=1
def near(a,b,t=2e-8):
    return float(np.max(np.abs(a-b)))<=t*(1+max(float(np.max(np.abs(a))),float(np.max(np.abs(b)))))
def frame(n):
    j=np.arange(n)
    v=sum(np.exp(-np.pi*(j+q*n)**2/n) for q in range(-7,8));v=v/np.linalg.norm(v)
    return np.array([np.roll(v,k)*np.exp(2j*np.pi*j*l/n) for k,l in itertools.product(range(n),repeat=2)])
def evaluate(x,m):
    r=np.eye(x.shape[-1])[None,:,:]
    for j in range(m):r=np.einsum('jab,wbc->wjac',x,r).reshape(-1,x.shape[-1],x.shape[-1])
    return np.trace(r,axis1=-2,axis2=-1)
def transformed(tv,kerns):
    t=tv
    for i,b in enumerate(kerns):
        t=np.tensordot(b,t,axes=([1],[i]));t=np.moveaxis(t,0,i)
    return t
def go(n,m):
    g=frame(n);q=n*n;J=np.ones((q,q));D=J.shape[0]
    E=g[:,:,None]*g.conj()[:,None,:]/n
    check(near(sum(E),np.eye(n)),'exact_frame_control')
    U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    A=evaluate(E@U,m);v=A.conj().reshape([q]*m);p=np.trace(np.linalg.matrix_power(U,m))
    check(near(A.sum(),p),'matrix_trace_before_all_reductions')
    words=np.array(list(itertools.product(range(q),repeat=m)))
    # Unequal cell sizes, physical coherent Gram, a non-real PSD kernel, and null capacity.
    alloc=np.arange(q)%(n+1);alloc[-1]=0
    M=len(set(alloc));B0=(alloc[:,None]==alloc).astype(float)
    ten=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
    G=ten@ten.conj().T/q+np.eye(q);one=np.ones(q)
    kernels=[(B0,1/M),(abs(g.conj()@g.T)**2,1/n),(G,1/np.vdot(one,np.linalg.solve(G,one)).real),(np.diag(np.arange(q)),0.)]
    P=np.eye(q)[words].sum(axis=1)
    for k,(B,t) in enumerate(kernels):
        C=B-t*J
        check(np.linalg.eigvalsh(C)[0]>=-1e-8 and np.linalg.eigvalsh(B-(t+.015)*J)[0]<-1e-8,'capacity_is_largest_PSD_minorant')
        a=[];b=[];sets=list(range(1<<m))
        for s in sets:
            a.append(np.vdot(v,transformed(v,[B if s>>j&1 else J for j in range(m)])))
            b.append(np.vdot(v,transformed(v,[C if s>>j&1 else J for j in range(m)])))
        for s in sets:
            rhs=sum(t**(s.bit_count()-i.bit_count())*b[i] for i in sets if i&s==i)
            check(near(a[s],rhs),'all_subset_marginal_scalar_residual_exact')
            check(b[s].real>=-1e-8 and abs(b[s].imag)<1e-8,'centered_Gram_positive')
            check(a[s].real+1e-8>=t**s.bit_count()*abs(p)**2,'individual_signed_floor')
        for z in (0.,.71,-1.,-.7+1.3j,-1/t if t else -3.1):
            lhs=np.vdot(v,transformed(v,[J+z*B]*m))
            rhs=sum(z**s.bit_count()*(1+t*z)**(m-s.bit_count())*b[s] for s in sets)
            check(near(lhs,rhs),'polynomial_including_pole_and_alternating')
        z=np.array([.37*(i+1) for i in range(m)])*(1+.2j)
        L=np.vdot(v,transformed(v,[J+h*B for h in z]))
        R=np.prod(1+t*z)*np.vdot(v,transformed(v,[J+h/(1+t*h)*C for h in z]))
        check(near(L,R),'inhomogeneous_temporal_polynomial')
        for off in range(m):
            rolled=np.transpose(v,tuple((i+off)%m for i in range(m)))
            check(near(rolled,v),'cyclic_start_true_amplitude')
        if m<=3:
            GramB=P@B@P.T;GramC=P@C@P.T;weights=(A[:,None]*A.conj()[None,:])
            for s in (.035,.12,.21):
                l=np.sum(weights*np.exp(s*GramB));r=np.sum(weights*np.exp(s*GramC))
                check(near(l,np.exp(s*t*m*m)*r) and r.real+1e-8>=abs(p)**2,'whole_word_dense_Gaussian_second_moment')
            T=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
            W=T@T.conj().T/(10*m)
            gB=sum(W[i,j]*B[words[:,i,None],words[None,:,j]] for i,j in itertools.product(range(m),repeat=2))
            gC=sum(W[i,j]*C[words[:,i,None],words[None,:,j]] for i,j in itertools.product(range(m),repeat=2))
            check(near(gB-gC,t*W.sum()) and np.linalg.eigvalsh(gC)[0]>-1e-7,'nonreal_temporal_covariance_and_scalar')
            check(near(np.sum(weights*np.exp(gB)),np.exp(t*W.sum())*np.sum(weights*np.exp(gC))),'nonreal_temporal_all_orders')
        ev,Q=np.linalg.eigh(C);sig=Q@np.diag(np.sqrt(np.maximum(ev,0)))
        z0=sig@(rng.normal(size=q)+1j*rng.normal(size=q))/np.sqrt(2);xi=(rng.normal()+1j*rng.normal())/np.sqrt(2)
        for s in (.07,.18):
            def AAt(v):return np.einsum('i,iab->ab',np.exp(np.sqrt(s)*v),E)@U
            az,bz=AAt(z0+np.sqrt(t)*xi),AAt(z0)
            check(near(np.linalg.matrix_power(az,m),np.exp(m*np.sqrt(s*t)*xi)*np.linalg.matrix_power(bz,m)),'quenched_physical_common_scalar_pathwise')
            check(near(np.trace(np.linalg.matrix_power(az,m)),sum(A*np.exp(np.sqrt(s)*((z0+np.sqrt(t)*xi)[words].sum(axis=1))))),'full_signed_quenched_words_vs_matrices')
        if m>=4:
            for perm in itertools.permutations(range(m)):
                if any(perm==tuple((j+h)%m for j in range(m)) for h in range(m)):continue
                w=np.transpose(v,perm)
                val=np.vdot(v,transformed(w,[B]*m))
                if not near(val,a[-1],1e-9):c['strictly_wrong_asynchronous_identification_witnesses']+=1
                if abs(val.imag)>1e-8:c['nonreal_wrong_asynchronous_Gram_witnesses']+=1
for n,m in ((2,2),(2,3),(2,4),(2,5),(3,2),(5,1)):go(n,m)
for n in range(3,1800,2):
    k=math.isqrt(n)+(math.isqrt(n)**2!=n);r=(n+k-1)//k;M=r*r
    check(abs(n-M)<=3*math.sqrt(n)+2 and k*k<=4*n,'ragged_geometric_Planck_count')
check(c['strictly_wrong_asynchronous_identification_witnesses']>=10,'asynchronous_negative_control_present')
# Fine independent and coarse shared unitary *phase* scaling differ: a global real phase has no change.
for m in (1,3,29,101):check(abs(abs(np.exp(.731j*m))**2-1)<1e-13,'real_common_phase_is_not_holomorphic_variance')
print(json.dumps({'scope':'finite algebra and negative controls, not native eigenphase limits','checks':dict(sorted(c.items())),'total':sum(c.values())},sort_keys=True,indent=2))
