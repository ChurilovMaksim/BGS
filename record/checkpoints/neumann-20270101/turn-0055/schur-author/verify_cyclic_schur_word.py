"""Finite cyclic Schur, true-adjoint swap, and Zeno negative controls. Not an asymptotic Half proof."""
from pathlib import Path
from hashlib import sha256
from itertools import product
from fractions import Fraction
from collections import Counter
import math
import numpy as np
from scipy.linalg import schur
from scipy.optimize import linear_sum_assignment
ct=Counter();rng=np.random.default_rng(411027519);here=Path(__file__).resolve().parent
def ck(k,t):
    if not bool(t):raise RuntimeError(k)
    ct[k]+=1
def near(k,a,b,tol=3e-8):
    ck(k,np.linalg.norm(np.asarray(a)-np.asarray(b))<=tol*(1+np.linalg.norm(b)))
def star(A):return A.conj().T
def sq(A):return np.sum(np.abs(A)**2,axis=0)
def seq(AA):
    T=np.eye(AA[0].shape[1],dtype=complex)
    for A in AA:T=A@T
    return T
def qpos(A):
    Q,R=np.linalg.qr(A);p=np.diag(R)/np.abs(np.diag(R));return Q*p,p.conj()[:,None]*R
def unit(d):
    return qpos(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
def twobranch(A):
    U,s,V=np.linalg.svd(A);d=np.sqrt(np.maximum(0,1-s**2))
    ck('true contraction unitary dilation in same dimension',s[0]<1+1e-10)
    Z=[(U*(s+1j*z*d))@V for z in (-1,1)]
    for B in Z:near('both physical branch matrices unitary',star(B)@B,np.eye(len(A)))
    near('two-unitary mean recovers nonnormal block',sum(Z)/2,A)
    return Z
def test_frame(BB,weights,S,F0,T,windows=True):
    r=F0.shape[1];m=len(BB);AA=[sum(w*B for w,B in zip(weights,Z)) for Z in BB]
    K=S@seq(AA);w0=weights[0];near('invariant selected Schur subflag exact residual',K@F0,F0@T)
    ck('retained nonzero determinant',min(abs(np.diag(T)))>1e-13)
    F=F0.copy();FF=[F];Rtot=np.eye(r,dtype=complex);es=[];jj=[]
    for A,Z in zip(AA,BB):
        F1,R=qpos(A@F)
        near('positive columnwise QR chronology',F1@R,A@F)
        near('true orthogonality retained',star(F1)@F1,np.eye(r))
        ck('upper triangular factor is contraction',np.linalg.norm(R,2)<1+1e-9)
        d=np.diag(R).real;near('strict positive diagonal has no phase',np.diag(R),d);ck('normalizing columns never null',min(d)>0)
        e=sum(w*sq(B@F-F1) for w,B in zip(weights,Z))
        near('independent each-column full branch variance equals diagonal loss',e,2*(1-d))
        ck('unshifted zero branch per-column cost',np.all(sq(Z[0]@F-F1)<=e/w0+1e-8))
        actual=sum(w*sq(star(Z[0])@B@F-F) for w,B in zip(weights,Z))
        ck('same-centre true label defect from zero atom',np.all(actual<=4*e/w0+1e-8))
        es.append(e);jj.append(d);FF.append(F1);F=F1;Rtot=R@Rtot
    es=np.array(es);di=np.diag(T)
    phase=di/abs(di);V=star(F0)@S@F
    near('closing flag is diagonal unitary, not mere subspace',V,np.diag(phase))
    near('signed exact endpoint individually',S@F,F0*phase)
    near('ordered upper triangular determinant bridge',V@Rtot,T)
    near('column phase times exact product loss',phase*np.prod(1-es/2,axis=0),di)
    ck('each entropy log budget including offdiagonals',np.all(es.sum(axis=0)<=-2*np.log(abs(di))+1e-8))
    near('selected signed trace, not trace norm',np.trace(T),sum(phase*np.prod(np.array(jj),axis=0)))
    near('sum-log determinant normalized r, no singular-value substitution',np.log(abs(di)).sum(),np.log(np.array(jj)).sum())
    if not windows:return
    for L in sorted({1,min(2,m),max(1,m//2),m}):
        Ej=es.mean(axis=1);Ss=[]
        for j in range(m-L+1):
            S0=Ej[j:j+L].sum();Ss.append(S0);H=np.eye(len(AA[0]),dtype=complex)
            for a in range(L):
                Z=BB[j+a];Fj=FF[j];Fa=FF[j+a]
                ck('common trajectory telescope normalized frame',sq(H@Fj-Fa).mean()<=L*S0/w0+1e-8)
                actual=sum(w*sq(star(H)@star(Z[0])@B@H@Fj-Fj).mean() for w,B in zip(weights,Z))
                ck('all tested clocks aligned on one initial frame',actual<=16*L*S0/w0+1e-8)
                H=Z[0]@H
            ck('last zero-clock transition included',sq(H@FF[j]-FF[j+L]).mean()<=L*S0/w0+1e-8)
        ck('nonwrapping Markov rolling sum',sum(Ss)<=L*sum(Ej)+1e-8)
def crafted():
    for d,m in product((3,4,6),(1,3,7)):
        S=unit(d);F=[unit(d) for _ in range(m)]
        phases=np.exp(1j*rng.uniform(-np.pi,np.pi,d))
        if m==3:phases=np.exp(1j*np.linspace(-.75,2.77,d))
        F+=[star(S)@(F[0]*phases)];Rs=[];AA=[]
        for j in range(m):
            R=np.triu((rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))*.026,1)
            np.fill_diagonal(R,rng.uniform(.39,.73,d));Rs.append(R)
            AA.append(F[j+1]@R@star(F[j]))
        BB=[twobranch(A) for A in AA];T=(phases[:,None]*seq(Rs))
        K=S@seq(AA);v=np.linalg.eigvals(K);target=np.diag(T);D=abs(v[:,None]-target[None,:]);a,b=linear_sum_assignment(D)
        near('independent eigenvalues, no orthonormal eigenbasis assumed',D[a,b],0,1e-7)
        for r in sorted({1,2,d-1,d}):test_frame(BB,[.5,.5],S,F[0][:,:r],T[:r,:r])
        ck('genuinely nonnormal examples',np.linalg.norm(K@star(K)-star(K)@K)>1e-7)
        ck('wrong endpoint singular trace excluded',sum(np.linalg.svd(K,compute_uv=False))>abs(np.trace(K))+1e-7)
def singular_jordan():
    for d in (3,5,7):
        R=np.diag(np.array([.56]*(d-1)+[0.]));R[0,1]=.22
        S=np.eye(d);AA=[R]*3;BB=[twobranch(A) for A in AA];K=seq(AA);T=K[:d-1,:d-1]
        ck('defective true eigenvalue loses orthonormal eigenvector count',d-np.linalg.matrix_rank(K-(.56**3)*S,tol=1e-9)==d-2)
        ck('null eigenvalue present before excluded from flag',np.linalg.matrix_rank(K)==d-1)
        for r in (1,2,d-1):test_frame(BB,[.5,.5],S,S[:,:r],T[:r,:r])
def adjoint_gates():
    # Entire End_0 of a two or three dimensional qudit; normalized HS basis. Generic probes, not a numerically certified BGS family.
    for n in (2,3):
        hb=[]
        for a in range(n):
            for b in range(a+1,n):
                E=np.zeros((n,n),dtype=complex);E[a,b]=1
                hb.extend([(E+star(E))/np.sqrt(2),1j*(E-star(E))/np.sqrt(2)])
        for k in range(1,n):hb.append(np.diag(([1]*k+[-k]+[0]*(n-k-1)))/np.sqrt(k*(k+1)))
        hb=np.array(hb);d=len(hb)
        def ad(U):
            M=U@hb@star(U)
            return np.einsum('iab,jab->ij',hb.conj(),M)
        S=np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
        for m in ((2,4,6) if n==2 else (2,3)):
            # True adjoints on each tape; auxiliary l is shared, never independently chosen by the two legs.
            a=[[unit(n) for _ in range(2)] for j in range(m)];b=[[unit(n) for _ in range(2)] for j in range(m)]
            BB=[[np.kron(ad(x),ad(y)) for x,y in zip(xs,ys)] for xs,ys in zip(a,b)]
            w=[.43,.57];K=S@seq([w[0]*z[0]+w[1]*z[1] for z in BB])
            ev=np.linalg.eigvals(K);T,F,r=schur(K,output='complex',sort=lambda x: abs(x)>1e-8 and x.real>=-1e-13)
            ck('physical paired Schur sorted nonzero arc not singular flag',r>0)
            test_frame(BB,w,S,F[:,:r],T[:r,:r],windows=n==2)
            total=0;bad=0;plain=0
            for tags in product((0,1),repeat=m):
                z=np.prod([w[t] for t in tags]);A=seq([a[j][tags[j]] for j in range(m)]);B=seq([b[j][tags[j]] for j in range(m)])
                v=abs(np.trace(A@B))**2-1;C=seq([BB[j][tags[j]] for j in range(m)])
                near('correct actual End0 swap trace in each common word',np.trace(S@C),v)
                near('unclosed trace is product of marginal adjoint characters',np.trace(C),(abs(np.trace(A))**2-1)*(abs(np.trace(B))**2-1))
                total+=z*v;plain+=z*np.trace(C).real
                wrong=abs(np.trace(seq([a[j][tags[j]] for j in reversed(range(m))])@B))**2-1
                if abs(wrong-v)>1e-5:bad+=1
            near('exact common-clock signed trace survives independent time mixture',np.trace(K),total)
            ck('dropping actual endpoint changes signed result',abs(plain-total)>1e-5)
            ck('reversed chronology visible in word trace',bad>0)
def zeno():
    S=np.array([[0.,1.],[1.,0.]]);x=np.array([1.,0.]);I=np.eye(2)
    for m in (3,7,18,40,120):
        h=np.pi/(2*m);BB=[];P=[]
        for j in range(1,m+1):
            v=np.array([np.cos(j*h),np.sin(j*h)]);P.append(np.outer(v,v));BB.append([I,2*P[-1]-I])
        lam=np.cos(h)**m;K=S@seq(P)
        near('Zeno rotating rank-one path closes by swap in mean',K@x,lam*x)
        ck('global unshifted swap is perpendicular despite tiny summed cost',abs(np.dot(x,S@x))<1e-15)
        near('total exact Zeno squared clock cost',2*m*(1-np.cos(h)),sum(sum(sq(B@np.array([np.cos(j*h),np.sin(j*h)])-np.array([np.cos((j+1)*h),np.sin((j+1)*h)]))/2 for B in BB[j]) for j in range(m)))
        ck('Zeno sum loss tends zero at explicit inverse clock rate',2*m*(1-np.cos(h))<=np.pi**2/(4*m)+1e-12)
        test_frame(BB,[.5,.5],S,x[:,None],np.array([[lam]]),windows=m<=18)
def rational():
    for d,m in product(range(2,7),range(1,9)):
        x=[Fraction(3+(3*j+2*i)%7,11) for j in range(m) for i in range(d)];p=[math.prod(x[i::d]) for i in range(d)]
        for i in range(d):
            e=[2*(1-q) for q in x[i::d]]
            ck('exact rational all-block diagonal/exponential-free kernel',math.prod(1-v/2 for v in e)==p[i])
        signs=[1 if j%3 else -1 for j in range(d)]
        ck('signed rational defect sum unequal trace-norm comparator',sum(a*b for a,b in zip(p,signs))<sum(p))
def run():
    base='record/checkpoints/grothendieck-20270101/turn-1200/micro_universality/'
    for local,histor,want in [('native_signed_half_cyclic_schur_word_frame.md','','516e7e4657d1c62bdc568be9e1abbf2141e2953245617d4af9b399c28885b5f5'),('paired_full_trace_prerequisite.md',base+'native_anti_periodic_paired_holonomy_full_fiber_signed_trace_bridge.md','04f42149d3ec8cda649b9f629240b00deef1940384dfdcacf29d9d5bf38f9b0a'),('paired_trace_bridge_prerequisite.md',base+'native_anti_periodic_paired_rank_escape_singular_value_trace_bridge.md','be9393102c86c70d47304ef3b551f6f93bc29ca05ee5fdb773b0b8d6524fb0ea')]:
        ck('frozen main proof and two physical source pins',any(p.is_file() and sha256(p.read_bytes()).hexdigest()==want for a in (here,*here.parents) for name in (local,histor) for p in (a/name,)))
    crafted();singular_jordan();adjoint_gates();zeno();rational()
    print(*(k+': '+str(ct[k]) for k in sorted(ct)),sep='\n');print('PASS:',sum(ct.values()),'finite checked controls; signed closure, not Half asymptotics.')
if __name__=='__main__':run()
