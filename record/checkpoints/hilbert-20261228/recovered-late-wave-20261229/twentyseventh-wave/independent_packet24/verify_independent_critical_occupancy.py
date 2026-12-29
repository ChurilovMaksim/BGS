"""Finite independent controls for localized generator-phase critical occupancy.
Generic finite unitaries and exact combinatorics only; not a native tower simulation.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import numpy as np
from scipy.linalg import schur
from itertools import product
from math import ceil,pi
rng=np.random.default_rng(202612280024)
maxerr=0.
cov_count=span_count=degenerate=power_count=canonical_count=0
def op(A): return np.linalg.norm(A,2)
def chord_grid(n,u,v): return abs(np.exp(2j*pi*(u-v)/n)-1)
def cycd(n,a,b):return abs((np.asarray(a)-np.asarray(b)+n/2)%n-n/2)
def histogram(x,n): return np.bincount(np.floor(np.asarray(x)%n).astype(int),minlength=n)
def cpow(x,n,k):
    cut=np.unique(np.r_[0.,n,np.asarray(x)%n,(np.asarray(x)-2)%n])
    mid=(cut[:-1]+cut[1:])/2
    z=((np.asarray(x)[None,:]-mid[:,None])%n<2).sum(axis=1)
    return float(np.sum(np.diff(cut)*z**k)/n)
def diffpow(x,y,n,k):
    cut=np.unique(np.r_[0.,n,np.asarray(x)%n,(np.asarray(x)-2)%n,np.asarray(y)%n,(np.asarray(y)-2)%n])
    mid=(cut[:-1]+cut[1:])/2
    a=((np.asarray(x)[None,:]-mid[:,None])%n<2).sum(axis=1)
    b=((np.asarray(y)[None,:]-mid[:,None])%n<2).sum(axis=1)
    return float(np.sum(np.diff(cut)*abs(a**k-b**k))/n)
for n in (15,31,63):
    # Stable cut at +/-pi. Original phase list includes exactly repeated angles,
    # narrow clusters, isolated points and bins adjacent to the circle seam.
    x=np.sort(rng.choice(np.arange(-n/3,n/3,.17),n,replace=True));x[:4]=x[3];x[-4:]=x[-4];x[n//2]=0.;x.sort()
    lam=np.exp(2j*pi*x/n)
    Q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    U=Q@np.diag(lam)@Q.conj().T
    eps=.8/n
    labels=np.arange(1,n+1)
    words=np.arange(1<<int(np.ceil(np.log2(n+1))))
    # Orthogonal Walsh characters on one common bit word: joint dependence,
    # centered pairwise uncorrelated without independence.
    sig=np.array([[(-1)**int((int(m)&int(i)).bit_count()) for i in labels] for m in words])
    d=eps*sig*np.linspace(.31,1.,n)[None,:]
    cov=d.T@d/len(d);assert op(cov-np.diag(np.diag(cov)))<1e-12
    assert max(np.diag(cov))<=eps**2+1e-15
    bins=np.floor(x%n).astype(int);K=int(np.sqrt(n)//2)
    for j in np.unique(bins):
        in_old=cycd(n,bins,j)<=K
        X=Q[:,in_old];P=X@X.conj().T;R=in_old.sum()
        Hmax=np.diag(P).real.max()
        G=abs(P)**2;assert np.linalg.eigvalsh(G).min()>-1e-12
        vals=[]
        for row in d:
            S=X.conj().T@(row[:,None]*X);vals.append(np.linalg.norm(S,'fro')**2)
        actual=np.mean(vals);rhs=np.trace(G@cov)
        assert abs(actual-rhs)<1e-12
        assert actual<=eps**2*Hmax*R+1e-12
        cov_count+=1
    for row in d[np.arange(min(5,len(d)))]:
        for s in (0.,.07,.27,.68,1.):
            V=np.exp(1j*s*row)[:,None]*U
            T,W=schur(V,output='complex')
            theta=np.angle(np.diag(T));perm=np.argsort(theta);theta=theta[perm];W=W[:,perm]
            assert np.max(abs(theta-2*pi*x/n))<=s*eps+1e-11
            assert np.linalg.norm(W.conj().T@W-np.eye(n),'fro')<1e-10
            for j in np.unique(bins):
                sel=bins==j;X=W[:,sel];rank=int(sel.sum())
                in_old=cycd(n,bins,j)<=K
                P=Q[:,in_old]@Q[:,in_old].conj().T
                # A cluster at a repeated old angle belongs to one bin even
                # if the perturbed eigenbasis is arbitrary inside that block.
                degenerate+=int(s==0 and len(set(x[sel]))<rank)
                outside=Q[:,~in_old]
                gap=np.min(abs(lam[~in_old]-np.exp(2j*pi*(j+.5)/n))) if outside.shape[1] else 1.
                l=op(outside.conj().T@X) if outside.shape[1] else 0.
                if outside.shape[1]:
                    err=op((U-np.exp(2j*pi*(j+.5)/n)*np.eye(n))@X)
                    assert l*gap<=err+1e-11
                diag_full=X.conj().T@(row[:,None]*X)
                PX=P@X;diag_old=PX.conj().T@(row[:,None]*PX)
                assert op(diag_full-diag_old)<=2*eps*l+1e-11
                C=P@(row[:,None]*P)
                vel=np.sum(abs(np.diag(diag_full)))
                assert vel<=np.sqrt(rank)*np.linalg.norm(C,'fro')+2*eps*rank*l+1e-11
                span_count+=1
            if s==1:
                y=theta*n/(2*pi);shift=y-x
                for k in (2,3,4,5):
                    a=histogram(x,n);q=cpow(x,n,k);p=cpow(y,n,k)
                    m=np.array([a[cycd(n,np.arange(n),j)<=4].sum() for j in range(n)])
                    z=np.bincount(bins,weights=abs(shift),minlength=n)
                    bound=2*k*np.dot(z,m.astype(float)**(k-1))/n
                    assert np.mean(a.astype(float)**k)<=q+1e-10
                    assert q<=3**k*np.mean(a.astype(float)**k)+1e-10
                    assert diffpow(x,y,n,k)<=bound+1e-9
                    assert abs(p-q)<=diffpow(x,y,n,k)+1e-9
                    power_count+=1
# Exact exponents: the bracket optimum K~(B²/h)^(1/3) and E vanish for
# h=N^-a, B=N^c with 0<=c<a/(3k+1), 0<a<=1/2.
expo=0
for k in range(2,31):
    for den in range(2,21):
        a=F(1,den)
        for t in (F(0),F(1,5),F(1,2),F(99,100)):
            c=t*a/(3*k+1)
            p=(2*c+a)/3
            assert p<F(1,2)
            assert (p-a)/2==c-p==(c-a)/3
            assert k*c+(c-a)/3<0
            expo+=1
# Canonical kernel derivative finite sampling, actual tent-squared w.
worst=0.
for n in (15,41,101,241):
    m=np.arange(n,2*n+1);t=m/n;w=16*np.maximum(0,1-4*abs(t-1.5))**2
    J=np.r_[np.linspace(0,n/2,503),np.linspace(n/2,n,401)]
    der=abs(np.exp(2j*pi*J[:,None]*m/n)@(2j*pi*t*w/n))
    rat=der*(1+cycd(n,J,0))**2
    assert max(rat)<500
    worst=max(worst,max(rat));canonical_count+=len(J)
print(f"PASS exact covariance {cov_count} and whole moving-span/compression {span_count} (degenerate-bin controls {degenerate})")
print(f"PASS critical endpoint/count common-origin tests {power_count}; exact scale exponent tests {expo}")
print(f"PASS canonical sampled derivative decay {canonical_count}, max weighted derivative {worst:.6g}")
print("Finite generic controls only; no native occupancy estimate or full formalization.")
