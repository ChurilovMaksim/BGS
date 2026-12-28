if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from fractions import Fraction as F
from random import Random
import numpy as np
rng=Random(2026122904);ng=np.random.default_rng(2026122904)
# Actual p=41 depth source subgrids and arbitrary common-origin cuts, exact
# centered distances and numerical cot harmonic bounds after deleting one nearest tooth.
harmonic_checks=0;worstratio=0.
for n in [1,2,3,4]:
    N=41**n; T=5*N//41
    for r in range(n):
        H=41**r;teeth=np.arange(0,T,H,dtype=np.int64)
        for _ in range(24):
            j=rng.randrange(T);z=F(rng.choice([-1,1])*rng.randrange(1,100),800)
            # Exact integer-modulus circular distances in units of 1/z.denominator.
            q=z.denominator; raw=(q*(j-teeth)+z.numerator)%(q*T)
            dd=np.minimum(raw,q*T-raw);near=np.argmin(dd);far=np.delete(dd,near)
            if len(far): assert 2*int(far.min())>=H*q
            # The sorted kth remaining distance ≥c k H, exact rational comparison.
            far.sort();assert np.all(2*far>=q*H*np.arange(1,len(far)+1))
            # Cot weights via stable centered absolute distances.
            weights=abs(1/np.tan(np.pi*far/(q*T)))
            bound=N/H*np.log(2*N);ratio=float(weights.sum()/bound)
            assert ratio<4;worstratio=max(worstratio,ratio);harmonic_checks+=1

# Finite depth-block nearest-column rank and Hermitian index truncation oracle.
def neg(A):return int(np.sum(np.linalg.eigvalsh((A+A.conj().T)/2)<-1e-8))
rank_checks=0;defects=0;nonzero=0
for T in [5,15,45]:
    n={5:1,15:2,45:3}[T]
    labels=[];depth=[]
    for r in range(n):
        for l in range(0,T,3**r):
            labels.extend([l]*2);depth.extend([r]*2)
    labels.append(0);depth.append(n);labels=np.array(labels);depth=np.array(depth);N=len(labels)
    e0=np.where(depth==0)[0]
    for _ in range(4):
        Z=ng.normal(size=(len(e0),len(e0)))+1j*ng.normal(size=(len(e0),len(e0)))
        A=np.zeros((N,N),complex);A[np.ix_(e0,e0)]=(Z+Z.conj().T)/(5*np.sqrt(N))
        for r in range(1,n+1):
            er=np.where(depth==r)[0];Z=(ng.normal(size=(len(e0),len(er)))+1j*ng.normal(size=(len(e0),len(er))))/(3*np.sqrt(N))
            A[np.ix_(e0,er)]=Z;A[np.ix_(er,e0)]=Z.conj().T
        j=int(ng.integers(T));eta=float(ng.uniform(.01,.12))*float(ng.choice([-1,1]));theta=2*np.pi*labels/T;cut=2*np.pi*(j+eta)/T
        d=np.tan((cut-theta)/2); R=1/np.sqrt(abs(d));J=np.diag(np.sign(d))
        far=np.zeros_like(A); far_components=[];rankbudget=0;farbound=0.
        for r in range(n+1):
            er=np.where(depth==r)[0]; sub=np.unique(labels[er]); dist=np.minimum((j+eta-sub)%T,(sub-j-eta)%T);near=int(sub[np.argmin(dist)])
            remove=er[labels[er]==near];keep=er[labels[er]!=near];rankbudget+=2*len(remove)
            L=np.zeros_like(A);Fpart=np.zeros_like(A)
            if r==0:L[np.ix_(e0,e0)]=A[np.ix_(e0,e0)];Fpart[np.ix_(keep,keep)]=A[np.ix_(keep,keep)]
            else:L[np.ix_(e0,er)]=A[np.ix_(e0,er)];Fpart[np.ix_(e0,keep)]=A[np.ix_(e0,keep)]
            factor=1 if r==0 else 2
            Q=np.linalg.norm(R[:,None]*Fpart*R[None,:],'fro')**2
            far_components.append(factor*Q)
            blockmax=0.
            for l in np.unique(labels[e0]):
                Lrow=e0[labels[e0]==l]
                for lp in sub:
                    col=er[labels[er]==lp];blockmax=max(blockmax,np.linalg.norm(L[np.ix_(Lrow,col)],'fro')**2)
            g={int(l):abs(1/np.tan((cut-2*np.pi*l/T)/2)) for l in np.unique(labels)}
            est=blockmax*sum(g[l] for l in np.unique(labels[e0]))*sum(g[l] for l in np.unique(labels[keep]))
            assert Q<=est+1e-8*max(1,est)
            farbound+=factor*est
            far+=Fpart if r==0 else Fpart+Fpart.conj().T
        near=A-far
        assert np.linalg.norm(near-near.conj().T)<1e-10 and np.linalg.norm(far-far.conj().T)<1e-10
        assert np.linalg.matrix_rank(near,tol=1e-8)<=rankbudget<=16*(n+1)
        Bf=R[:,None]*far*R[None,:];Bn=R[:,None]*near*R[None,:]
        assert abs(np.linalg.norm(Bf,'fro')**2-sum(far_components))<1e-8*max(1,farbound)
        assert np.linalg.norm(Bf,'fro')**2<=farbound+1e-8*max(1,farbound)
        for delta in [.001,.05,.18,.4]:
            v,W=np.linalg.eigh(A);X=(W*np.tan(delta*v/2))@W.conj().T;E=X-delta*A/2;Be=R[:,None]*E*R[None,:]
            B=delta*(Bn+Bf)/2+Be
            defect=abs(neg(J-B)-neg(J));defects+=defect;nonzero+=defect>0
            assert defect<=rankbudget+np.linalg.norm(delta*Bf/2+Be,'fro')**2+1e-8
            rank_checks+=1
assert nonzero>0
# Exact depth series exponents and max times mean inequality; threshold identity.
exp_checks=0
for n in range(1,101):
    for r in range(n+1):
        # M_r p^-r exponent
        x=2*r+F(2,3)*max(0,n-2*r)
        if r<=n/2:assert x==F(2*n,3)+F(2*r,3)
        else:assert x>=n
        assert x>=F(2*n,3)
        exp_checks+=1
for k in range(2,41):
    eta=F(1,3)+F(1,6*k)
    assert 2*k*eta==1+F(2,3)*(k-1)
    assert eta< F(1,2) and 6*eta<3
    for _ in range(25):
        q=[rng.randrange(25) for _ in range(41)]
        assert sum(z**k for z in q)<=max(q)**(k-1)*sum(q)
        # all fixed k have a positive margin over the unified exponent 1/3.
        assert 2*k*F(1,3)<1+F(2,3)*(k-1)
        exp_checks+=1
print(f'PASS: {harmonic_checks} actual sparse-grid nearest deletion controls (max harmonic ratio {worstratio:.3g}); {rank_checks} finite weighted depth rank/inertia tests ({nonzero} nonzero, {defects} total defects); {exp_checks} exact series/exponent/max-mean controls.')
print('Finite constituent controls only, no actual asymptotic or fixed-coupling claim.')
