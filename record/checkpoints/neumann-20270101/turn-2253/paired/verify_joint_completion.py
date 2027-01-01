#!/usr/bin/env python3
"""Independent finite falsification suite for frozen completion and short restart.
No physical BGS asymptotic or dependent Gaussian contraction is inferred by testing.
Run also python -OO with single BLAS thread for reproducibility."""
import hashlib
from pathlib import Path
from fractions import Fraction as Q
import itertools, json, os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy.linalg import block_diag
BASE=Path(__file__).resolve().parent
counts={}
def check(k, x):
    if not bool(x): raise ValueError("FAILED: "+ k)
    counts[k]=counts.get(k,0)+1
for f,h in {
    "paired_lie_covariance_completion.md":"230c8e4f19401a868650fc9e8d9dcc60b453437042fcfd9f541627f001d061a8",
    "paired_lie_covariance_short_restart.md":"6d84da85a2a6db841b700e4b28a7099695889dba8c10aaacb22da68dff7a560d",
    "NativeLieCovarianceFinite.lean":"17189a079f5322691b5da81ff833ac9a4d2d80fde03fc06d63d8cbe9af7141bd"}.items():
    check("pinned-source-sha",hashlib.sha256((BASE/f).read_bytes()).hexdigest()==h)
def omd(x,y):
    return [4*(x[(i+1)%3]*y[(i+2)%3]+x[(i+2)%3]*y[(i+1)%3]) for i in range(3)]
def rot(x):return [(x[0]+x[1])/2,(x[1]+x[0])/2,x[2]]
a=Q(1,128); b=Q(1,1024)
for q in range(1,13):
    for i in range(q+1):
        for j in range(q-i+1):
            s=[Q(i,q),Q(j,q),Q(q-i-j,q)]
            y=[Q(0)]*3
            for n in range(5):
                c=omd(y,y); m=rot(y)
                z=[sl+a*ml+b*cl for sl,ml,cl in zip(s,m,c)]
                check("rational-monotone",all(zl>=yl for zl,yl in zip(z,y)))
                check("rational-trace-variance",sum(z)<=2 and sum(z)>=1)
                check("rational-joint-order",all(zl>=a*ml+b*cl for zl,ml,cl in zip(z,m,c)))
                if n>0:
                    t=sum(y); yn=[yl/t for yl in y]
                    # t in the normalized *next* iterate is only the input trace.
                    rec=[zi/t for zi in z]
                    check("rational-normalization",all(rv==sv/t+a*mv+b*t*cv for rv,sv,mv,cv in zip(rec,s,rot(yn),omd(yn,yn))))
                y=z
S=[Q(1,2),Q(1,2),Q(0)]
check("naive-same-support-falsifier", omd(S,S)==[0,0,2] and S[2]==0)
iso=[Q(1,3)]*3
check("compact-rank-control",omd(iso,iso)==[Q(8,3)*v for v in iso])
check("coefficient-falsifier", Q(1024,1024) +2*a+16*b<=2 and 2*a+128*b<Q(1,2) and 18*a+64*b<Q(1,3) and Q(6,5)+128*b>1)
check("restart-scale-exponents", 1-Q(3,10000)>Q(2499,2500) and min(1-Q(3,10000),Q(2499,2500))==Q(2499,2500) and min(1-Q(1,2),Q(2499,2500))==Q(1,2))
# Correlating signs on opposite shores fixes cross-summand covariance; scrambling
# one sign erases it though both separate marginal laws are unchanged.
for i,j in itertools.product(range(3),repeat=2):
    ma=Q(1,2)*sum(r*r for r in [-1,1])
    wrong=Q(1,4)*sum(r*s for r,s in itertools.product([-1,1],repeat=2))
    check("exact-cross-shore-scramble",ma==1 and wrong==0)
rng=np.random.default_rng(20270101)
def basis(n):
    k=[]
    for i,j in itertools.combinations(range(n),2):
        X=np.zeros((n,n),complex); X[i,j]=X[j,i]=np.sqrt(n/2); k.append(X)
        Y=np.zeros((n,n),complex); Y[i,j]=1j*np.sqrt(n/2); Y[j,i]=Y[i,j].conjugate(); k.append(Y)
    for i in range(1,n):
        H=np.zeros((n,n),complex); H[np.arange(i),np.arange(i)]=1;H[i,i]=-i
        k.append(H*np.sqrt(n/(i*(i+1))))
    return np.array(k)
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z)
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))
def adj(U,base):
    return np.einsum("kab,jba->kj",base,U@base@U.conj().T).real/len(U)
def ket(n):
    x=rng.normal(size=n)+1j*rng.normal(size=n);return x/np.linalg.norm(x)
def sym(y):return (y+y.conj().T)/2
def eig(y):return np.linalg.eigvalsh(sym(y))
def op(y):return float(np.max(np.abs(eig(y))))
def sq(y):
    val,vec=np.linalg.eigh(sym(y))
    return (vec*np.sqrt(np.maximum(val,0)))@vec.conj().T
def variance(y,base):
    h=len(base)
    return max(op(np.einsum('ij,iab,jbc->ac',y[c:c+h,c:c+h],base,base,optimize=True)) for c in [0,h])
def cov(d,rank):
    a0=rng.normal(size=(d,rank)); q=a0@a0.T;return q/q.trace()
def R4(U,V):return np.kron(np.kron(U,U.conj()),np.kron(V,V.conj()))
F=float(a)
for n in [2,3]:
    base=basis(n); h=len(base); d=2*h; E=np.eye(d)
    bi=np.array([[1j*(x@y-y@x) for y in base] for x in base])
    l0=np.einsum("kab,ijba->kij",base,bi).real/n
    l=np.zeros((d,d,d)); l[:h,:h,:h]=l0;l[h:,h:,h:]=l0
    lf=l.reshape((d,d*d))
    def om(y,z):return sym(lf @ np.kron(y,z) @ lf.T)
    labels=[(np.eye(n),np.eye(n))]+[(haar(n),haar(n)) for _ in range(3)]
    p=[0.5,0.2,0.2,0.1]
    R=[R4(x,y) for x,y in labels]
    u=[block_diag(adj(x,base),adj(y,base)) for x,y in labels]
    for g,r in zip(u,R):check("true-adjoint-isometry",op(g@g.T-E)<3e-13)
    def mix(y):return sym(sum(p0*g@y@g.T for p0,g in zip(p,u)))
    def hel(y):
        t=sq(y);return sum(p0*np.linalg.norm(g@t@g.T-t,"fro")**2 for p0,g in zip(p,u))
    eye=np.eye(n); eye2=np.eye(n*n)
    jb=[]
    for c in range(2):
        for x in base:
            jx=np.kron(x,eye)-np.kron(eye,x.conj())
            jb.append(np.kron(jx,eye2) if c==0 else np.kron(eye2,jx))
    jb=np.array(jb)
    for idx,rank in enumerate([1,2,h,d-1,d]):
        y=cov(d,rank); z=cov(d,max(d-rank,1))
        vy=variance(y,base); vz=variance(z,base)
        T=om(y,z); tol=3e-11
        check("mixed-bracket-PSD",eig(T)[0]>=-tol)
        check("mixed-physical-variance",variance(T,base)<=4*vy*vz+tol)
        check("mixed-covariance-op",op(T)<=4*min(vy*op(z),vz*op(y))+tol)
        psi=ket(n**4); columns=(jb@psi).T
        W=sym(columns.conj().T@columns).real
        ward=lambda Y: (W*Y).sum()
        e2=sum(pg*np.linalg.norm(r.conj().T@psi-psi)**2 for pg,r in zip(p,R))
        check("genuine-four-leg-Ward",ward(T)<=32*(vy*ward(z)+vz*ward(y))+tol)
        check("genuine-four-leg-unary",ward(mix(y))<=2*ward(y)+32*vy*e2+tol)
        D=max(1,vy); B=1/(1024*D); X=np.zeros((d,d))
        for jj in range(12):
            new=sym(y+F*mix(X)+B*om(X,X))
            check("Loewner-iterate",eig(new-X)[0]>=-tol)
            check("four-leg-iterate-invariants",variance(new,base)<=2*D+tol and op(new)<=2*op(y)+tol)
            X=new
        t=X.trace(); Z=X/t; SZ=sq(Z); M=mix(Z); O=om(Z,Z)
        rem=sym(Z-F*M-B*t*O)
        check("true-mixed-unitary-fixed-point",np.linalg.norm(rem-y/t,"fro")<tol)
        check("normalized-joint-Loewner",eig(rem)[0]>=-tol)
        check("same-law-Hellinger",hel(Z)<=3*hel(y)/t+tol)
        check("genuine-four-leg-completed-Ward",ward(Z)<=2*(ward(y)+64*F*D*e2)/t+tol)
        so=lf@np.kron(SZ,SZ)
        check("coherent-bracket-Gram",np.linalg.norm(so@so.T-O,"fro")<tol)
        # three-leaf tensor, not a repeatedly used or diagonalized underlying leaf.
        three=om(O,Z)
        check("three-leaf-Loewner",eig(Z-(B*t)**2*three)[0]>=-tol)
        qvals,qvec=np.linalg.eigh(Z)
        for k in range(d):
            Qp=qvec[:,:d-k]
            tail=lambda Y: np.trace(Qp.T@Y@Qp)
            check("top-d-intrinsic-witness",B*t*tail(O)<=tail(Z)+tol)
            check("growing-word-at-three", (B*t)**2*tail(three)<=tail(Z)+tol)
            if k:
                check("coherent-cutoff-operator",B*t*op(Qp.T@so@so.T@Qp)<=qvals[d-k-1]+tol)
        # Genuine paired v. marginally identical decorrelated law must differ on
        # deliberately mixed covariance, despite equal one-coordinate diagonals.
        wrong=np.zeros_like(y)
        for i,j in itertools.product(range(len(labels)),repeat=2):
            u0=block_diag(u[i][:h,:h],u[j][h:,h:]);wrong+=p[i]*p[j]*u0@y@u0.T
        check("matrix-cross-shore-negative",np.linalg.norm(mix(y)-wrong,'fro')>1e-4 and np.linalg.norm((mix(y)-wrong)[:h,:h],'fro')<tol and np.linalg.norm((mix(y)-wrong)[h:,h:],'fro')<tol)
        # test the physical covariance identity, not only its loose norm bounds
        for g,r in zip(u,R):
            C=np.einsum('ij,ikl->jkl',g,jb)
            check("coupled-four-leg-equivariance",np.max(abs((r@jb@r.conj().T)-C))<tol)
print(json.dumps({"status":"PASS","total":sum(counts.values()),"categories":counts},sort_keys=True))
