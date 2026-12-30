#!/usr/bin/env python3
"""Independent finite all-rank algebra controls; no asymptotic or literal tiny-kick numerical claim."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE: finite checks must be enabled.")
import itertools as it
import json
from collections import defaultdict
from math import comb
import numpy as np
from scipy.linalg import expm
def req(v,label):
    if not v: raise RuntimeError(label)
def subs(n,k):return [tuple(x) for x in it.combinations(range(n),k)]
def ext(U,S):
    if len(S[0])==0:return np.ones((1,1),complex)
    T=np.array(S)
    return np.array([np.linalg.det(U[s[None,:,None],T[:,None,:]]) for s in T])
def lap(S,W):
    n=len(W); ix={x:i for i,x in enumerate(S)}
    L=np.zeros((len(S),len(S)))
    for i,x in enumerate(S):
        Q=set(x)
        for a in Q:
            for b in range(n):
                if b not in Q:
                    j=ix[tuple(sorted((Q-{a})|{b}))]
                    L[i,i]+=W[a,b];L[i,j]-=W[a,b]
    return L
def up(n,k):
    S=subs(n,k);T=subs(n,k+1)
    return np.array([[int(set(s)<=set(t)) for s in S]for t in T],int)
def native(n,t):
    c=defaultdict(lambda:[0,0])
    for u,a in ((-7,-1),(0,2),(7,-1)):
        for v,b in ((-1,1),(0,2),(1,1)):
            for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
                z=c[k+u+v,l];z[0]+=a*b*r;z[1]+=a*b*i
    c[7,0][0]+=2000;c[-7,0][0]+=2000;c[0,0][0]-=400
    x=np.arange(n);xx,yy=np.meshgrid(x,x,indexing='ij')
    M=np.exp((2j*np.pi/n)*((-pow(8,-1,n)*(3*xx*xx-2*xx*yy+3*yy*yy))%n))/np.sqrt(n)
    A=np.zeros_like(M)
    for (q,l),(u,v) in c.items():
        A[x,(x+l)%n]+=(u+1j*v)/4000*np.exp((2j*np.pi/n)*((q*(x+l*pow(2,-1,n)))%n))
    req(np.linalg.norm(A-A.conj().T)<1e-12,'native Hermitian symbol')
    return expm(1j*n*t*A)@M
def run():
    rng=np.random.default_rng(20261230)
    checks=defaultdict(int); worst=defaultdict(float)
    def chk_err(name,a,tol=2e-8):
        checks[name]+=1;worst[name]=max(worst[name],float(a));req(a<=tol,(name,a))
    for n in range(2,11):
        for r in range(n):
            A=up(n,r);low=up(n,r-1) if r else np.empty((1,0),dtype=int)
            req(np.array_equal(A.T@A-low@low.T,(n-2*r)*np.eye(len(A.T),dtype=int)),('up_down',n,r));checks['exact_up_down']+=1
        for ell in range(1,n//2+1):
            S=subs(n,ell); ev,B=np.linalg.eigh(lap(S,np.ones((n,n))/n))
            Z=B[:,np.isclose(ev,ell*(n-ell+1)/n,atol=1e-8,rtol=0)]
            last=Z.copy()
            for r in range(1,n-2*ell+1):
                Up=up(n,ell+r-1); c=r*(n-2*ell-r+1); nxt=Up@last
                chk_err('up_harmonic_factor',np.linalg.norm(Up.T@nxt-c*last)/max(1,np.linalg.norm(last)))
                # Normalized up-image must land in the asserted harmonic level.
                E=lap(subs(n,ell+r),np.ones((n,n))/n); value=ell*(n-ell+1)/n
                chk_err('up_harmonic_level',np.linalg.norm(E@nxt-value*nxt)/max(1,np.linalg.norm(nxt)))
                chk_err('up_isometry',np.linalg.norm(nxt.T@nxt-c*last.T@last)/max(1,c*np.linalg.norm(last.T@last)))
                last=nxt
    mats=[]
    for n in range(3,10):
        x=np.arange(n); mats.append(('Fourier',np.exp(2j*np.pi*x[:,None]*x[None,:]/n)/np.sqrt(n)))
        for j in range(2):
            Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); V,R=np.linalg.qr(Z)
            mats.append(('Haar_stress',V))
    for n in (3,5,7,9):
        mats.extend([('native_bare',native(n,0)),('native_nonliteral_stress',native(n,.17))])
    for typ,U in mats:
        n=len(U);chk_err('unitarity',np.linalg.norm(U.conj().T@U-np.eye(n)))
        P=np.abs(U)**2;J=np.ones((n,n))/n;rho=np.linalg.norm(P-J,2);G=P@P.T;H=G-J
        L=1;Gpow=G.copy()
        while Gpow.min()<1/(2*n)-1e-12:
            Gpow=Gpow@G;L+=1;req(L<100,'path length cap')
        sumhs=0.
        for k in range(n+1):
            S=subs(n,k);d=len(S);V=ext(U,S);Q=np.abs(V)**2;sumhs+=np.sum(Q**2)
            chk_err('bistochastic',max(np.max(abs(Q.sum(0)-1)),np.max(abs(Q.sum(1)-1))))
            LJ=lap(S,J);LG=lap(S,G);LH=LG-LJ
            chk_err('path_form_bound',max(0.,-np.linalg.eigvalsh(8*L*L*LG-LJ)[0]))
            ev,B=np.linalg.eigh(LJ);delta=np.array([[len(set(x)^set(y)) for y in S]for x in S])
            ns=np.array([[int(i in s) for s in S]for i in range(n)])
            for l in range(min(k,n-k)+1):
                val=l*(n-l+1)/n; select=np.isclose(ev,val,atol=1e-8,rtol=0);Z=B[:,select]
                req(Z.shape[1]==comb(n,l)-(comb(n,l-1) if l else 0),('Johnson dim',n,k,l))
                checks['Johnson_dim']+=1
                Pr=Z@Z.T;chk_err('harmonic_reducing',np.linalg.norm(Q@Pr-Pr@Q))
                if not l:continue
                qnorm=np.linalg.norm(Z.T@Q@Z,2)**2
                chk_err('graded_gap_bound',max(0.,qnorm-((l-1)/n+2*rho*rho)))
                chk_err('constant_path_gap',max(0.,qnorm-(1-1/(16*L*L))))
                chk_err('transported_LH_lower',max(0.,-np.linalg.eigvalsh(Z.T@LH@Z)[0]-2*l*rho*rho))
                f=Z@(rng.normal(size=Z.shape[1])+1j*rng.normal(size=Z.shape[1]));f/=np.linalg.norm(f)
                A=V.conj().T@(f[:,None]*V)
                chk_err('body_support',np.linalg.norm(A[delta>2*l]))
                diff=A-np.diag(np.diag(A))
                e=np.sum(delta*np.abs(A)**2)
                chk_err('commutator_identity',abs(e-2*(f.conj()@LG@f).real))
                chk_err('loss_bound',max(0.,e-2*l*np.linalg.norm(diff)**2))
                # Explicit one-body mode number matrices in exterior basis by conjugation.
                for i in range(n):
                    Ni=(V*ns[i][None,:])@V.conj().T
                    # Orient V consistently: V diag(n_i) V*; lhs [Ni,X_f].
                    if i==0:
                        lhs=np.linalg.norm(Ni*(f[None,:]-f[:,None]))**2
                        rhs=0.
                        ix={s:j for j,s in enumerate(S)}
                        for j,s in enumerate(S):
                            R=set(s)
                            for a in R:
                                for b in range(n):
                                    if b not in R:
                                        z=ix[tuple(sorted((R-{a})|{b}))]
                                        rhs+=P[a,i]*P[b,i]*abs(f[j]-f[z])**2
                        chk_err('single_mode_CAR',abs(lhs-rhs))
            checks['rank_cases']+=1
        if n<=6:
            BB=np.block([[np.zeros_like(U),U],[U.conj().T,np.zeros_like(U)]])
            total=0.
            for k in range(2*n+1):
                for S in subs(2*n,k):
                    val=1 if not S else np.linalg.det(BB[np.ix_(S,S)])
                    if sum(s<n for s in S)*2!=k:chk_err('rectangular_minor_zero',abs(val))
                    total+=abs(val)**2
            chk_err('block_HS_identity',abs(total-sumhs))
        if n<=3:
            for m in (1,2):
                coeffs=[]
                for eps in it.product((-1.,1.),repeat=n*m):
                    V=U.copy()
                    A=np.eye(n,dtype=complex)
                    for j in range(m): A=np.array(eps[j*n:(j+1)*n])[:,None]*(U@A)
                    coeffs.append(np.array([np.trace(ext(A,subs(n,k))) for k in range(n+1)]))
                D=np.array(coeffs);Gm=D.T@D.conj()/len(D)
                target=np.diag([np.trace(np.linalg.matrix_power(np.abs(ext(U,subs(n,k)))**2,m))for k in range(n+1)])
                chk_err('masked_secular_gram',np.linalg.norm(Gm-target))
    return {'checks':dict(checks),'max_errors':dict(worst),'matrix_cases':len(mats),'scope':'Finite exterior all-rank harmonic, commutator, block determinant and binary torus Fourier tests; native nonliteral stress explicitly separate; no asymptotic or literal-kick numerical inference.'}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
