"""Independent finite falsifier for 40d67d8d and the sharp analytic peer extension."""
from collections import Counter
from fractions import Fraction as F
import json, math
import numpy as np
rng=np.random.default_rng(128241);C=Counter()
def ck(k,t):
    if not t: raise ArithmeticError(k)
    C[k]+=1
def g(m,n): return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def norm(x): return np.linalg.norm(x,'fro')
def trn(x): return sum(np.linalg.svd(x,compute_uv=False))
def res(a,M): return np.linalg.inv(np.eye(M.shape[0])+a*M)
def qr(n): return np.linalg.qr(g(n,n))[0]
def pt(T,n):return np.trace(T.reshape(n,n,n,n),axis1=1,axis2=3)
for i in range(30):
    for j in range(30):
        x=F(i,8);y=F(j,9)
        ck('exact_mixed_coefficient',2*(x+y)/((1+x)**2*(1+y)**2)<=F(1,2))
for n in (1,2,3,7):
    for m in (1,2,4,8):
        for a in (.013,.25,1.,3.,41.):
            for mode in ('full','rankone','zero'):
                A=g(m,n)
                if mode=='rankone':A=A[:,:1]@g(1,n)
                if mode=='zero':A=np.zeros_like(A)
                E=g(m,n);R=res(a,A.conj().T@A);D=-a*R@(A.conj().T@E+E.conj().T@A)@R
                ck('all_rectangular_derivatives',norm(D)<=math.sqrt(a/2)*norm(E)+6e-10)
                h=1e-6;Rp=res(a,(A+h*E).conj().T@(A+h*E));Rm=res(a,(A-h*E).conj().T@(A-h*E))
                ck('complex_real_tangent',norm((Rp-Rm)/(2*h)-D)<8e-6*(1+norm(D)))
                B=A+.27*E;Rd=R-res(a,B.conj().T@B)
                ck('global_segment_bound',norm(Rd)<=math.sqrt(a/2)*.27*norm(E)+1e-9 and trn(Rd)<=math.sqrt(a*n/2)*.27*norm(E)+1e-9)
for d in (1,2,6,9):
    for a in (.125,1.,3.,23.):
        n=2*d
        A=np.kron(np.eye(d),np.diag([a**-.5,0.]));E=np.kron(np.eye(d),np.array([[0,1.],[0,0.]]))
        R=res(a,A.T@A);D=-a*R@(A.T@E+E.T@A)@R
        ck('sharp_additive_HS',abs(norm(D)/norm(E)-math.sqrt(a/2))<1e-11)
        ck('sharp_additive_trace',abs(trn(D)/(math.sqrt(n)*norm(E))-math.sqrt(a/2))<1e-11)
for n in (2,3,5):
    q=n*n
    for m in (2,5,11):
        Y=g(m,q); Z=g(m,q)/math.sqrt(q);a=.31
        stack=lambda T:np.concatenate([T[:,i::n] for i in range(n)],axis=0)
        A=stack(Y);B=stack(Z)
        ck('one_shore_gram_order',norm(A.conj().T@A-pt(Y.conj().T@Y,n))<2e-10)
        ck('stack_HS_isometry',abs(norm(A-B)-norm(Y-Z))<2e-11)
        R=res(a,pt(Y.conj().T@Y,n));R1=res(a,pt(Z.conj().T@Z,n))
        ck('bounded_reciprocal_stack',trn(R1-R)<=math.sqrt(a*n/2)*norm(Y-Z)+1e-10)
        for eta in (.02,.1,.3,.7):
            T=g(m,m);T*=eta/np.linalg.norm(T,2); Z=(np.eye(m)+T)@Y
            R1=res(a,pt(Z.conj().T@Z,n))
            ck('noncommuting_order_bound',np.linalg.norm(R1-R,2)<=eta/(2-eta)+1e-10)
for j in range(1,90):
    e=F(j,100);s=1-e;t=1/s
    ck('sharp_relative_scalar',abs(1/(1+t)-1/(1+s*s*t))==e/(2-e))
# True scalar unitary Cayley family, not unconstrained phase coordinates.
for m in (3,7,17,41,97,181):
    N=m**4;r=1-1/N;b=N;bp=N+N//m
    K=lambda v:(1-r)*(1-1j*v)/((1+r)-1j*(1-r)*v)
    val=abs(K(bp)-K(b))
    ck('relative_but_superadditive',.26<m*val<.43 and val*N>math.sqrt(N)*(.25*m))
    R=lambda v:1/(1+N*abs(K(v))**2)
    ck('relative_high_trace',abs(R(b)-R(bp))<1/m and N*abs(K(b))**2>.18*N)
    for v in (b,bp):
        native=-(1+1j*v)/(1-1j*v)
        ck('unitary_Cayley_realized',abs(abs(native)-1)<1e-13 and abs(abs(K(v))**2-(1-r)**2/abs(1-r*native)**2)<1e-6)
# Physical stationary/compressed metric, connected and deliberately disconnected surrogate eigenbases.
for n in (3,4,7,10):
    for b in (1,2):
        if b==1: V=qr(n)
        else:
            V=np.eye(n,dtype=complex);V[:2,:2]=qr(2);V[2:,2:]=qr(n-2)
        p=abs(V)**2;isdiag=np.eye(n,dtype=bool).reshape(-1);isQ=~isdiag
        Z=np.column_stack([np.kron(v,v.conj()) for v in V.T])
        E=Z@Z.conj().T; QZ=Z[isQ,:];QEQ=QZ@QZ.conj().T;H=np.eye(len(QEQ))-QEQ
        U,s,_=np.linalg.svd(QZ,full_matrices=False)
        U=U[:,s>1e-7];F0=U@U.conj().T
        ck('physical_rank',len(U.T)==n-b)
        ck('stationary_scalar',norm(pt(E,n)-np.eye(n))<2e-11)
        ck('stationary_weight',abs(E.diagonal()[isdiag].sum().real-(p**2).sum())<1e-10)
        ck('general_FH_trace',abs(np.trace(F0@H).real-((p**2).sum()-b))<2e-10)
        if b==1:ck('connected_intensity_excess',abs(np.trace(F0@H).real-((p-1/n)**2).sum())<2e-10)
        else:ck('disconnected_negative',abs(np.trace(F0@H).real-((p-1/n)**2).sum())>.9)
        spec=np.kron(V,V.conj()); stationary=np.eye(n,dtype=bool).reshape(-1)
        for k in range(4):
            W=np.diag(rng.random(n*n)*(~stationary))@spec.conj().T[:,isQ]
            ck('right_phase_erasure',norm(W@F0)**2<=np.trace(F0@H).real+1e-9)
            # Right polar is exactly an isometry on supp(I-H)^perp.
            ck('metric_identity_on_complement',norm((H-np.eye(len(H)))@(np.eye(len(H))-F0))<1e-10)
print(json.dumps({'controls':dict(sorted(C.items())),'total':sum(C.values()),'scope':'independent finite tests; raw unbounded criterion not deduced'},sort_keys=True))
