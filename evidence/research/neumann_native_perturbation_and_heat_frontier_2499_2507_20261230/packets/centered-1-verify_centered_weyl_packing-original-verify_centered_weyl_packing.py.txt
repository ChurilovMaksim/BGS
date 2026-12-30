#!/usr/bin/env python3
"""Independent implementations within author finite suite: physical overlaps, Weyl traces, HS frames and real dynamics."""
if not __debug__:raise RuntimeError('No optimized verifier mode.')
import itertools as it,json,math
from collections import Counter
import numpy as np
from scipy.linalg import expm
cnt=Counter();rng=np.random.default_rng(2026123047)
def ck(v,k):
    if not bool(v):raise AssertionError(k)
    cnt[k]+=1
def near(x,y,eps=3e-8):return np.max(abs(x-y))<=eps*(1+max(np.max(abs(x)),np.max(abs(y))))
def e(x):return np.exp(2j*np.pi*x)
def gauss(n):
    j=np.arange(n);v=sum(np.exp(-np.pi*(j+q*n)**2/n) for q in range(-6,7));return v/np.linalg.norm(v)
def build(n,alt):
    j=np.arange(n);labels=list(it.product(range(n),repeat=2))
    W=np.array([np.diag(e(u*(j+l/2)/n))@np.roll(np.eye(n),l,axis=1) for u,l in labels])
    g=gauss(n) if not alt else (rng.normal(size=n)+1j*rng.normal(size=n));g=g/np.linalg.norm(g)
    gs=W@g;G=gs@g.conj();E=gs[:,:,None]*gs.conj()[:,None,:]/n;q=n*n
    B=abs(gs.conj()@gs.T)**2;C=B-1/n
    ck(near(B.sum(1),n*np.ones(q)) and np.linalg.eigvalsh(C)[0]>=-1e-9,'physical_scalar_completely_removed')
    X=np.array(labels);om=X[:,[0]]*X[None,:,1]-X[:,[1]]*X[None,:,0]
    ck(near(e(om/n)@abs(G)**2/n,abs(G)**2),'self_dual_finite_Moyal_normalization')
    Q=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    th=np.arange(n)/n if not alt else np.sort(rng.uniform(size=n));U=Q@np.diag(e(th))@Q.conj().T
    mov={};ps={};UU={};ud={}
    def at(m):
        if m not in mov:
            F=Q@np.diag(e(m*th))@Q.conj().T;UU[m]=F;ps[m]=np.trace(F)
            a=np.einsum('dab,ab->d',W.conj(),F)/n;ud[m]=a
            z=np.einsum('xa,ab,xb->x',gs.conj(),F,gs)
            u0=n*np.sum(abs(G[1:])**4*abs(a[1:])**2)
            v0=np.dot(z,C@z.conj())/n**2
            ck(near(u0,v0),'full_contact_vs_centered_marked_power')
            mov[m]=u0
        return mov[m]
    ev,R=np.linalg.eigh(C);root=R@np.diag(np.sqrt(np.where(ev>1e-10,ev,0)))@R.T
    H=np.einsum('ij,iab->jab',root,E)
    ck(np.max(np.abs(np.trace(H,axis1=-2,axis2=-1)))<1e-9,'exact_tracefree_unitary_generators')
    for m in (1,2,4,9):
        val=at(m);lin=np.einsum('jab,ba->j',H,UU[m])
        ck(near(np.vdot(lin,lin),val),'real_centered_covariance_ensemble_derivative_norm')
        for _ in range(3):
            z=rng.normal(size=q);Hz=np.einsum('j,jab->ab',z,H);h=1e-5
            out=(np.trace(np.linalg.matrix_power(expm(1j*h*Hz)@U,m))-np.trace(np.linalg.matrix_power(expm(-1j*h*Hz)@U,m)))/(2*h)
            ck(near(out,1j*m*np.dot(lin,z),3e-6),'genuine_exponential_unitary_tangent')
    mu=np.zeros((n,n),dtype=complex)
    AJ=np.einsum('ai,dab,bi->id',Q.conj(),W.conj().transpose(0,2,1),Q)
    F=AJ[:,1:]*abs(G[None,1:])**2;h=F.conj()@F.T
    for side in tuple(sorted({2,math.ceil(np.sqrt(2*n))})):
        ss=list(it.product(range(min(n,side)),repeat=2));ids=[a*n+b for a,b in ss];s=len(ss)
        ds={(u-v)%n*n+(a-b)%n for u,a in ss for v,b in ss}
        rho=min(abs(G[d])**4 for d in ds if d)
        ck(np.min(np.diag(h).real)>=rho*(s/n-1)-1e-8,'whole_eigenbasis_centered_uncertainty')
        for L in (3,n+2):
            ms=np.arange(1-L,L);v=1-abs(ms)/L
            for a in (-2*n,0,n//2,n+2):
                ar=[0,a];rr=[];ee=[];gram=[]
                for A in ar:
                    rr.append(sum(c*at(A+int(k)) for k,c in zip(ms,v))/L)
                    ee.append(sum(c*abs(ps[A+int(k)])**2 for k,c in zip(ms,v))/(n*L))
                    rows=np.stack([(W[x]@Q@np.diag(e((A+k)*th))@Q.conj().T).ravel()/np.sqrt(n) for x in ids for k in range(L)])
                    gram.append(rows.conj().T@rows)
                ck(rr[0]>=rho*(s/n-ee[0])-1e-9 and sum(rr)>=rho*(2*s/n-sum(ee))-1e-9,'both_finite_frame_inequalities')
                cross=np.trace(gram[0]@gram[1]);upper=s*L*L/n*(rho*ee[1]+rr[1]);ck(rho*cross.real<=upper+1e-8,'explicit_matrix_frame_vs_Weyl_scalar_split')
                ck(np.trace(gram[0]@gram[0]+gram[0]@gram[1]).real>=2*(s*L/n)**2-1e-8,'exact_translated_frame_rank_lower')
    delta=min((th[(j+1)%n]-th[j])%1 for j in range(n));L=math.ceil(2/delta)
    dif=th[:,None]-th[None,:]
    with np.errstate(divide='ignore',invalid='ignore'):
        kern=np.where(abs(dif)<1e-16,1,(np.sin(np.pi*L*dif)/(L*np.sin(np.pi*dif)))**2)
    for a in (-135,0,57):
        mat=kern*e(a*dif)
        ck(np.linalg.eigvalsh(mat)[0]>=1-np.pi**2/(12*L*L*delta*delta)-1e-10,'resolved_window_whole_Gram_floor')
    if n<=5:
        Z=e(np.array(list(it.product(range(3),repeat=n)))/3);mean=np.trace(h).real/n
        def values(z):return np.einsum('ri,ij,rj->r',z.conj(),h,z).real/n
        y=values(Z);x2=(np.trace(h).real**2+np.vdot(h,h).real-np.sum(abs(np.diag(h))**2))/n**2
        ck(near(y.mean(),mean) and near(np.mean(y*y),x2),'exact_third_root_torus_second_and_fourth_moments')
        z=sum(w*values(Z*e(k*th)[None,:]) for w,k in zip([.23,.47,.3],[-13,0,57]))
        ck(np.mean(z*z)<=2*mean*mean+1e-9 and np.mean(z>=mean/2)>=.125,'profile_preserves_positive_density_lower')
for dim in (3,5,7,9):
    for alt in (False,True):build(dim,alt)
for n in (33,63,105,151):
    g=gauss(n);t=np.arange(n);vals=[]
    for m in range(math.ceil(1.25*n),math.floor(1.75*n)+1):
        a=abs(np.vdot(g,e(m*t/n)*g))**4;vals.append(n*a)
    ck(max(vals)<=3*n*np.exp(-np.pi*n/8)+1e-12,'bare_clock_on_literal_tent_negative_control')
print(json.dumps({'scope':'finite actual Hilbert-space objects and nonnative negative matrices only','checks':dict(sorted(cnt.items())),'total':sum(cnt.values())},sort_keys=True,indent=2))
