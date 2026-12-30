"""Finite exact profile-energy and noncommuting weighted calendar checks.
No native asymptotic profile or form factor is asserted.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools, json, math, random
from collections import Counter
import numpy as np


def exact(c):
    rng=random.Random(22241)
    for n in range(3,10):
        for a in itertools.product((0,1,2), repeat=n):
            # E of disjoint label masks, even when they share geometric bins.
            masks=[[0]*n for _ in range(3)]
            for i,v in enumerate(a):
                for _ in range(v):
                    masks[rng.randrange(3)][i]+=1
            es=sum(sum(v*v for v in m) for m in masks)
            assert es<=sum(v*v for v in a)
            shifted=[]
            for m in masks:
                split=[rng.randrange(v+1) for v in m]
                # A shifted grid has bins made of disjoint pieces from adjacent old bins.
                q=[split[i]+m[(i+1)%n]-split[(i+1)%n] for i in range(n)]
                assert sum(q)==sum(m)
                assert sum(v*v for v in q)<=2*sum(v*v for v in m)
                shifted.append(q)
            assert sum(sum(v*v for v in m) for m in shifted)<=2*sum(v*v for v in a)
            c["exact_disjoint_shifted_grid_energy"]+=1
            # Autocorrelation of a masked subset is not the squared sum of
            # its unsigned Fourier-coefficient amplitudes.
            full=[sum(a[i]*a[(i+k)%n] for i in range(n)) for k in range(n)]
            pieces=[sum(sum(m[i]*m[(i+k)%n] for i in range(n)) for m in masks) for k in range(n)]
            cross=[sum(masks[r][i]*masks[s][(i+k)%n] for i in range(n)
                       for r in range(3) for s in range(3) if r!=s) for k in range(n)]
            assert all(x==y+z for x,y,z in zip(full,pieces,cross))
            assert all(z>=0 for z in cross)
            c["exact_positive_pair_split"]+=1
    # Finite low-rank and diffuse decomposition for calendar t=1, spectrum
    # supported at integer unfolded sites. The calendar is exactly diagonal
    # on distinct atoms; coincident label multiplicity produces one eigenvalue.
    for h in range(5,101,2):
        N=h*h
        heavy=[2*h,h,h//2]
        assert sum(heavy)<N
        light=N-sum(heavy)
        norm2=light+sum(v*v for v in heavy)
        # Traces of even powers in true Frobenius units; scale by norm2 rationally.
        for k in (2,4,6,8):
            full=Q(light+sum(v**k for v in heavy),norm2**(k//2))
            profiles=sum((Q(v**k,norm2**(k//2)) for v in heavy),Q())
            diffuse=Q(light,norm2**(k//2))
            assert full==profiles+diffuse
            if k>2:
                assert full>profiles and diffuse<=Q(1,light**(k//2-1))
            c["exact_weighted_calendar_cumulant_split"]+=1
        # The Gaussian part has a large number of tiny eigenvalues; moment
        # order >=3 declines despite nonvanishing second moment.
        assert Q(light,norm2)>Q(1,20)
        assert Q(light,norm2**2)<Q(1,light+1)


def calendar(x,N,t):
    d=np.subtract.outer(x,x)
    j=int(N*t); r=N*t-j
    # Exact finite geometric sum, with integer grid masking and interpolation.
    a=-2j*np.pi*d/N
    tiny=np.abs(np.expm1(a))<1e-12
    ans=np.empty_like(a)
    ans[tiny]=j
    ans[~tiny]=np.expm1(j*a[~tiny])/np.expm1(a[~tiny])
    return (ans+r*np.exp(j*a))/N


def limit_calendar(x,t):
    d=np.subtract.outer(x,x)
    return t*np.exp(-1j*np.pi*t*d)*np.sinc(t*d)


def hs(A):
    return float(np.sum(abs(A)**2))


def make(N):
    h=int(np.sqrt(N))
    x0=np.array([.21,.64,1.23]); x1=N/3+np.array([.12,.87,1.91])
    w0=np.array([h,max(1,h//2),max(1,h//3)]);w1=np.array([max(1,h//2),h,max(1,h//4)])
    radius=int(N**.2)+2
    pool=np.arange(N,dtype=float)+.371
    dist=lambda x,y: np.minimum(abs(x-y),N-abs(x-y))
    pool=pool[(dist(pool,.75)>radius)&(dist(pool,N/3+1)>radius)]
    take=N-int(w0.sum()+w1.sum())
    if len(pool)<take:
        pool=np.arange(N,dtype=float)+.371
        pool=pool[(dist(pool,.75)>1.3)&(dist(pool,N/3+1)>1.7)]
    assert len(pool)>=take
    x=np.r_[x0,x1,pool[:take]]
    w=np.r_[w0,w1,np.ones(take,dtype=int)]
    assert w.sum()==N
    p=np.argsort(x);z=x[p];v=w[p]
    # Count radius-one ordered pairs without allocating N^2.
    zz=np.r_[z-N,z,z+N]; vv=np.r_[v,v,v]
    vvsum=np.r_[0,np.cumsum(vv)]
    B=sum(int(m)*(int(vvsum[np.searchsorted(zz,y+1+1e-12,side="right")])-int(vvsum[np.searchsorted(zz,y-1-1e-12,side="left")]))
          for y,m in zip(z,v))
    return x,w,B


def numerical(c):
    for N in (101,257,503,1009,2003,4001):
        x,w,B=make(N); R=math.sqrt(B)
        scale=np.sqrt(w/R)
        times=(.17,.73,1.39)
        for t in times:
            for labels in (np.arange(3),np.arange(3,6)):
                xx=x[labels];f=scale[labels]
                A=calendar(xx,N,t)*f[:,None]*f[None,:]
                L=limit_calendar(xx,t)*f[:,None]*f[None,:]
                assert np.max(abs(A-A.conj().T))<1e-12
                assert np.linalg.eigvalsh(A)[0]>-1e-12
                assert np.linalg.eigvalsh(L)[0]>-1e-12
                assert math.sqrt(hs(A-L))<16/N
                c["calendar_profile_HS_kernel_convergence"]+=1
                for s in times:
                    X=calendar(xx,N,s)*f[:,None]*f[None,:]
                    Y=limit_calendar(xx,s)*f[:,None]*f[None,:]
                    # Noncommuting joint covariance and trace-word comparison.
                    cov=np.trace(A@X).real
                    assert cov>=-1e-12 and abs(cov-np.trace(L@Y).real)<100/N
                    w1=np.trace(A@X@A@X).real;w2=np.trace(L@Y@L@Y).real
                    assert abs(w1-w2)<300/N
                    c["noncommuting_mixed_calendar_trace_controls"]+=1
                    if t!=s and hs(A@X-X@A)>1e-12:
                        c["noncommuting_wrong_date_independence_witness"]+=1
            # Separated profile cross kernel, uniformly normalized in pair units.
            xx=x[:6];f=scale[:6]
            full=calendar(xx,N,t)*f[:,None]*f[None,:]
            co=hs(full[:3,3:])+hs(full[3:,:3])
            assert co<120/N**2
            c["separated_profile_cross_HS"]+=1
            # Whole versus coordinates of multiplicity, at reasonable dimensions.
            if N<=257:
                full=calendar(x,N,t)*scale[:,None]*scale[None,:]
                d1=hs(full)
                raw=np.repeat(x,w)
                explicit=calendar(raw,N,t)/R
                d2=hs(explicit)
                assert abs(d1-d2)<1e-10
                vals=np.linalg.eigvalsh(explicit)
                vals2=np.linalg.eigvalsh(full)
                assert abs(sum(vals**4)-sum(vals2**4))<1e-10
                c["duplicate_label_weighted_HS_and_fourth"]+=1
                j=int(N*t); r=N*t-j
                dates=np.arange(j+1)
                a=np.ones(j+1);a[-1]=r
                p=np.exp(-2j*np.pi*np.outer(dates,x)/N)@w
                # Parseval includes both signs, varying finite weights and origin.
                # autocorr of clock weights from the same calendar.
                ac=np.correlate(a,a,mode="full")[j:]
                rhs=(ac[0]*abs(p[0])**2+2*np.dot(ac[1:],abs(p[1:])**2))/(N*N*B)
                assert abs(d1-rhs)<1e-10
                c["exact_calendar_pair_diffraction_identity_floating"]+=1
        # A noncompact weighted profile with infinite total mass and finite
        # squared-unit energy: discarded tails have shrinking HS norms.
    for k in (5,10,20,40):
        xx=np.arange(-4*k,4*k+1,dtype=float)+.17
        v=(1+abs(xx))**(-.75)
        z=np.sqrt(v)
        A=limit_calendar(xx,.77)*z[:,None]*z[None,:]
        inner=abs(xx)<k
        Acore=A.copy();Acore[~inner,:]=0;Acore[:,~inner]=0
        e_tail=sum(v[~inner]**2)
        assert hs(A-Acore)<25*math.sqrt(e_tail*sum(v*v))
        c["noncompact_squared_bin_tail_controls"]+=1
    assert c["noncommuting_wrong_date_independence_witness"]>=20


if __name__=="__main__":
    c=Counter();exact(c);numerical(c)
    print(json.dumps({"status":"PASS","counts":dict(sorted(c.items())),
       "scope":"Exact disjoint and shifted-bin energy, positive cyclic pair splitting, diagonal weighted cumulant identity; noncommuting finite calendar kernels, profile tails, duplicate label compression and diffraction. No native asymptotic or ramp evaluation."},sort_keys=True))
