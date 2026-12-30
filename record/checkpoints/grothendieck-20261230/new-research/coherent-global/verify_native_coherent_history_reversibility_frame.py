#!/usr/bin/env python3
"""Finite constituent checks: noncommutative rank telescope, exact completed
record, heralded and Choi duality. Exact rational and numerical controls only;
not a replay of the native asymptotic WKB or unmarked statistics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import json
import random
from fractions import Fraction as Q
import sympy as sp
import numpy as np
import mpmath as mp

rng = random.Random(253941)
nr = np.random.default_rng(293032)

def hs2(M):
    return sum(x*x for x in M)  # real rational controls only

def rank_telescope():
    checks = wrong = aggregate = 0
    for n in (2,3,4,5):
        for k in range(1,6):
            for _ in range(4):
                fam=[]
                for j in range(k):
                    local=[]
                    for i in range(2):
                        u=sp.Matrix([rng.randrange(-3,4) for _ in range(n)])
                        v=sp.Matrix([rng.randrange(-3,4) for _ in range(n)])
                        R=u*v.T
                        E=sp.Matrix(n,n,[rng.randrange(-3,4) for _ in range(n*n)])/13
                        local.append((R,E))
                    fam.append(local)
                err=sp.Integer(0); budget=sp.Integer(1)
                for f in fam: budget*=sum(hs2(x[1]) for x in f)
                for w in product(*fam):
                    B=sp.eye(n); T=sp.eye(n); S=sp.zeros(n)
                    reversed_bad=sp.eye(n)
                    for R,E in w:
                        S=(R+E)*S+R*T
                        T=E*T
                        B=(R+E)*B
                        reversed_bad=reversed_bad*E
                    assert B==S+T and S.rank()<=k
                    err+=hs2(T); checks+=1
                    if k>1 and T!=reversed_bad: wrong+=1
                assert err<=budget; aggregate+=1
    assert wrong>0
    return checks,aggregate,wrong

def completed_partition():
    # Exactly positive toy effects, the physical unitaries may be noncommuting
    # with them. Both local words and completion histories actually included.
    U=sp.Matrix([[3,-4],[4,3]])/5
    c=sp.Rational(3,5); tiny=sp.Rational(4,5)
    a=tiny*sp.Rational(12,13); b=tiny*sp.Rational(5,13)
    B=[sp.diag(a,b)*U,sp.diag(b,a)*U,c*U]
    R=[sp.diag(a,0)*U,sp.diag(0,a)*U,sp.zeros(2)]
    I=sp.eye(2)
    assert sum((z*z.T for z in B),sp.zeros(2))==I
    assert sum((z.T*z for z in B),sp.zeros(2))==I
    cases=0; partitions=0
    for r in range(2,7):
        err=sp.Integer(0); qnorm=sp.Integer(0); completion=sp.Integer(0)
        locbudget=sum(hs2(B[i]-R[i]) for i in (0,1))
        for w in product(range(3),repeat=r):
            P=sp.eye(2)
            for i in w:P=B[i]*P
            # The first good block of one date among the first two is enough.
            k=next((k for k in (0,1) if w[k]!=2),None)
            S=sp.zeros(2) if k is None else sp.eye(2)
            if k is not None:
                for j,i in enumerate(w):S=(R[i] if j==k else B[i])*S
            else: completion+=hs2(P)
            assert S.rank()<=1
            err+=hs2(P-S); qnorm+=hs2(P); cases+=1
        assert qnorm==2 and completion==2*c**4
        assert err<=2*locbudget+2*c**4; partitions+=1
    return cases,partitions

def frame_exact():
    # A nonflat exact two-dimensional trace-preserving frame (all E_ij).
    # Redundant fifth column is a rational isometric mixing of the first.
    V=sp.Matrix([[sp.Rational(9,25),0,0,0,sp.Rational(12,25)],
                 [0,sp.Rational(4,5),0,0,0],
                 [0,0,sp.Rational(4,5),0,0],
                 [0,0,0,sp.Rational(3,5),0]])
    J=V*V.T; Ji=J.inv(); P=V.T*Ji*V
    assert P*P==P and P.T==P
    targets=[sp.Matrix([1,0,0,1]),sp.Matrix([0,1,1,0]),
             sp.Matrix([1,0,0,-1]),sp.Matrix([0,1,-1,0]),
             sp.Matrix([3,4,-4,3])/5]
    unitchecks=0; E_sum=sp.zeros(5); Hsum=sp.zeros(4)
    p0=sp.Rational(9,50) # (1-eta)/4, eta=7/25.
    znull=sp.Matrix([4,0,0,0,-3]); assert V*znull==sp.zeros(4,1)
    for i,W in enumerate(targets):
        coef=V.T*Ji*W; assert V*coef==W and (coef.T*znull)[0]==0
        p=1/(W.T*Ji*W)[0]
        assert sp.Rational(9,50)<=p<=sp.Rational(8,25)
        E=p*coef*coef.T; assert E*E==E and V*E*V.T==p*W*W.T
        y=Ji*W; assert (y.T*(J-p*W*W.T)*y)[0]==0
        assert (y.T*(J-sp.Rational(101,100)*p*W*W.T)*y)[0]<0
        for x in range(-9,10):
            assert hs2(coef+x*znull)==hs2(coef)+x*x*hs2(znull)
            unitchecks+=1
        if i<4:
            H=p0*W*W.T; Hsum+=H; E_sum+=V.T*Ji*H*Ji*V
    assert Hsum==sp.eye(4)*sp.Rational(9,25)
    assert V*E_sum*V.T==Hsum
    # Check all principal minors exactly, including the redundant history direction.
    from itertools import combinations
    psd_checks=0
    for n in range(1,6):
        for ids in combinations(range(5),n):
            assert (sp.eye(5)-E_sum).extract(ids,ids).det()>=0; psd_checks+=1
    # Exact rectangular converse control.
    VL=V; VR=sp.Matrix([[1,0,sp.Rational(3,4)], [0,1,0]])
    JL=VL*VL.T; JR=VR*VR.T
    rectangular=0
    for trial in range(33):
        K=sp.Matrix(4,2,[rng.randrange(-5,6) for _ in range(8)])
        C=VL.T*JL.inv()*K*JR.inv()*VR
        assert VL*C*VR.T==K
        QL=sp.eye(5)-P; QR=sp.eye(3)-VR.T*JR.inv()*VR
        D=QL*sp.Matrix(5,3,[rng.randrange(-2,3) for _ in range(15)])
        D+=sp.Matrix(5,3,[rng.randrange(-2,3) for _ in range(15)])*QR
        assert VL*D*VR.T==sp.zeros(4,2)
        assert sum(a*b for a,b in zip(C,D))==0
        assert hs2(C+D)==hs2(C)+hs2(D); rectangular+=1
    return unitchecks,psd_checks,rectangular

def cmat(n,m):
    return nr.normal(size=(n,m))+1j*nr.normal(size=(n,m))
def adj(a):return a.conj().T
def psqrt(M):
    s,V=np.linalg.eigh(M);return (V*np.sqrt(np.maximum(s,0)))@adj(V)
def unitary(n):return np.linalg.qr(cmat(n,n))[0]
def hs2c(a):return float(np.linalg.norm(a,'fro')**2)
def fidelity_and_tensor():
    cases=0; feedback=0; compression=0; herald=0
    for n in (3,5,7):
        for k in (1,2,3):
            for _ in range(13):
                # Random coherent CP trace-preserving family, rank-one stack
                # decomposition and exact decoders. This is finite algebra;
                # no assumption of semiclassical scaling in these examples.
                X=cmat(3*n,n); X=np.linalg.qr(X)[0]
                B=[X[j*n:(j+1)*n] for j in range(3)]
                Rs=[]; Es=[]
                for b in B:
                    l,s,v=np.linalg.svd(b,full_matrices=False)
                    R=np.outer(l[:,0]*s[0],v[0]);Rs.append(R);Es.append(b-R)
                Fmax=sum(np.linalg.svd(b,compute_uv=False).sum()**2 for b in B)/n**2
                Fpolar=0
                for b in B:
                    l,s,v=np.linalg.svd(b,full_matrices=False)
                    C=adj(l@v)
                    Fpolar+=abs(np.trace(C@b))**2/n**2
                assert abs(Fmax-Fpolar)<1e-12; feedback+=1
                d=2 if n==3 else n-1; J=np.linalg.qr(cmat(n,d))[0]
                probs=0.; F=0.; residual=0.
                for ids in product(range(3),repeat=k):
                    b=np.eye(n,dtype=complex);s=np.zeros((n,n),complex);t=np.eye(n,dtype=complex)
                    for i in ids:
                        s=B[i]@s+Rs[i]@t;t=Es[i]@t;b=B[i]@b
                    assert np.linalg.norm(b-s-t)<1e-11
                    assert np.linalg.matrix_rank(s,tol=1e-10)<=k
                    # Independent output CPTNI Kraus matrices; maps to code.
                    Y=cmat(2*d,n);Y*=nr.random()/max(1,np.linalg.norm(Y,2));C=[Y[:d],Y[d:]]
                    assert np.linalg.norm(sum(adj(c)@c for c in C),2)<=1+1e-12
                    for c in C:
                        cb=c@b@J;probs+=hs2c(cb)/d;F+=abs(np.trace(cb))**2/d**2
                    residual+=hs2c(t);cases+=1
                budget=(sum(hs2c(e) for e in Es))**k
                assert residual<=budget+1e-12
                assert F**.5<=(k*probs/d)**.5+(1+(k/d)**.5)*(budget/d)**.5+1e-10
                herald+=1
    # Complete matrix compression, arbitrary complex targets and rectangular
    # history spaces, not diagonal selectors. Verify nuclear/HS/operator minima.
    for a,b in ((3,2),(4,7),(8,9),(9,9)):
        for _ in range(35):
            VL=cmat(a,a+3);VR=cmat(b,b+2);JL=VL@adj(VL);JR=VR@adj(VR)
            WL=adj(VL)@np.linalg.inv(psqrt(JL));WR=adj(VR)@np.linalg.inv(psqrt(JR))
            assert np.linalg.norm(adj(WL)@WL-np.eye(a))<1e-10
            K=cmat(a,b);M=np.linalg.solve(psqrt(JL),K)@np.linalg.inv(psqrt(JR));C=WL@M@adj(WR)
            assert np.linalg.norm(VL@C@adj(VR)-K)<1e-10
            E=(np.eye(a+3)-WL@adj(WL))@cmat(a+3,b+2)
            E+=cmat(a+3,b+2)@(np.eye(b+2)-WR@adj(WR))
            H=C+E
            assert np.linalg.norm(VL@H@adj(VR)-K)<1e-10
            sv=np.linalg.svd(C,compute_uv=False);sm=np.linalg.svd(M,compute_uv=False);sh=np.linalg.svd(H,compute_uv=False)
            assert np.linalg.norm(sv[:len(sm)]-sm)<1e-10
            for x,y in ((sv.sum(),sh.sum()),(sv[0],sh[0]),(np.linalg.norm(sv),np.linalg.norm(sh))):assert x<=y+1e-10
            compression+=1
    return cases,feedback,herald,compression

def actual_unitary(n):
    # Literal fixed pin; same mathematical midpoint definition used in the
    # existing 130-digit independent deck probe, calculated here independently.
    i,pi=mp.j,mp.pi; tau=mp.mpf('1e-80'); A=mp.matrix(n); M=mp.matrix(n)
    def r(x):return (1-mp.cos(14*pi*x))*(1+mp.cos(2*pi*x))
    for j in range(n):
        q=mp.mpf(j)/n
        A[j,j]=mp.cos(14*pi*q)+r(q)/10+r(q)*mp.sin(2*pi*q)/100-mp.mpf('0.1')
        for l in (-1,1):A[j,(j+l)%n]=r(q+mp.mpf(l)/(2*n)+mp.mpf('0.5'))*(-3-4*i*l)/1000
        for k in range(n):
            M[j,k]=mp.exp(2*pi*i*((-pow(8,-1,n)*(3*j*j-2*j*k+3*k*k))%n)/n)/mp.sqrt(n)
    U=mp.expm(i*tau*n*A)*M;tol=mp.mpf('1e-95')
    assert mp.norm(U.H*U-mp.eye(n))<tol and mp.norm(U-M)>tau
    return U

def actual_frame():
    # Exact full Weyl frame with actual U^m as target; high precision collective
    # synthesis identities. This toy matrix-unit instrument is not the fixed
    # small Gevrey aperture instrument used in the asymptotic theorem.
    mp.mp.dps=115;cases=0
    for n in (3,5,7,9):
        U=actual_unitary(n);tol=mp.mpf('1e-94')
        X=mp.matrix(n*n,n*n)
        for i,j in product(range(n),repeat=2):
            B=mp.matrix(n);B[i,j]=1/mp.sqrt(n);B=B*U
            col=i*n+j
            for a,b in product(range(n),repeat=2):X[a*n+b,col]=B[a,b]
        assert mp.norm(X*X.H-mp.eye(n*n)/n)<tol
        for m in (1,n,n+1):
            W=U**m;v=mp.matrix([W[a,b] for a,b in product(range(n),repeat=2)])
            c=n*X.H*v
            assert mp.norm(X*c-v)<tol
            assert abs((c.H*c)[0]-n*n)<tol
            cases+=1
    return cases

if __name__=='__main__':
    a,b,c=rank_telescope();d,e=completed_partition();f,g,h=frame_exact();i,j,k,l=fidelity_and_tensor();m=actual_frame()
    print(json.dumps({'status':'PASS','exact_rank_telescope_words':a,'exact_cartesian_budgets':b,
        'wrong_order_witnesses':c,'exact_completed_words':d,'exact_completed_durations':e,
        'exact_unitary_coefficient_cases':f,'exact_effect_principal_minors':g,'exact_rectangular_compression_cases':h,
        'complex_rank_telescope_words':i,'polar_feedback_optimum_checks':j,'heralded_fidelity_bounds':k,
        'complex_schatten_minimum_compressions':l,'literal_pin_high_precision_target_reconstructions':m,
        'scope':'finite algebra and literal fixed-pin targets in a toy full matrix-unit frame; no asymptotic inference'},indent=2,sort_keys=True))
