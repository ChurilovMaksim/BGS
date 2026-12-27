if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(20261228)

def dyadic(q):
    assert q>=1
    return 1 << (int(q).bit_length()-1)

# Exact integral transport arrays: cubic source conservation and per-target
# energy bound. Units here are bins, so distance is no larger than the
# absolute integer lifted shift. The analytic proof gives constant 256
# after raising the per-target inequality to the fourth power.
checks=0; targetchecks=0; cubes=0
for N in (17,41,97,205,512):
    for k in range(25):
        src=rng.integers(0,N,size=N)
        s=[int(x) for x in np.bincount(src,minlength=N)]
        dist=np.zeros(N,dtype=np.int64)
        I=rng.choice(N,size=min(N,max(1,k+1)),replace=False)
        dist[I]=rng.integers(-2*N,2*N+1,size=len(I))
        bad=abs(dist)>1; target=(src+dist)%N
        mat={};ener={}
        for i in np.where(bad)[0]:
            l=int(src[i]);j=int(target[i]);val=int(dist[i])
            mat.setdefault(j,{})[l]=mat.setdefault(j,{}).get(l,0)+1
            ener[j]=ener.get(j,0)+val*val
        Ssum=0;Esum=0;B2=0
        for j,row in mat.items():
            b=sum(row.values());S=sum(v**3 for v in row.values());E=ener[j]
            assert E>=b and S<=b**3<=E**3
            # Proved local transport bound after clearing the square root.
            assert b**4 <= 256*S*E
            # Verify explicit near/far split at integer radii, even saturation.
            for q in (1,2,4,8,N):
                near=sum(x for l,x in row.items() if min((l-j)%N,(j-l)%N)<=2*q)
                far=b-near
                assert far*q*q<=E
                assert near**3<= (4*q+1)**2*S
                checks+=1
            Ssum+=S;Esum+=E;B2+=b*b;targetchecks+=1
        assert Ssum<=sum(x**3 for x in s) and Esum==sum(int(v)**2 for v in dist[bad])
        assert B2**2<=256*Ssum*Esum
        cubes+=1

# Sharpness exponents and exact nontrivial source/target parameters.
# p in [1,3), choose alpha strictly between admissible lower and 1/4.
sharp_arith=0
for p0 in (F(1),F(2),F(5,2),F(11,4),F(29,10),F(299,100)):
    low=max(F(0),F(p0-2,2*(p0-1))) if p0>1 else F(0)
    alpha=(low+F(1,4))/2
    assert 0<alpha<F(1,4) and p0/2-(p0-1)*alpha<1
    sharp_arith+=1

# Numerical actual weighted clock kernel comparisons for arbitrary
# non-grid source spectra; no claim to evaluate native fixed tau.
def weight(m,N):
    return float(16*max(F(0),1-4*abs(F(int(m),N)-F(3,2)))**2)
def kernel(x,ms,ww):
    return sum(a*np.cos(m*x) for m,a in zip(ms,ww))
def labels(angles,N):
    j=np.floor((angles%(2*np.pi))*N/(2*np.pi)).astype(int)
    return np.minimum(j,N-1)
def kernel_env(j,k,N):
    d=np.minimum(abs(j[:,None]-k[None,:]),N-abs(j[:,None]-k[None,:]))
    return 1/(1+np.maximum(2*np.pi*(d-1),0)**2)

angular=0;pair=0;rare=0
for N in (23,41,73,137):
    ms=np.arange(5*N//4,7*N//4+1);ww=np.array([weight(m,N) for m in ms])
    for case in range(30):
        src=rng.integers(0,N,size=N)
        ang=(src+rng.random(N))*2*np.pi/N
        if case%2:
            eps=rng.normal(size=N)*0.03
            I=rng.choice(N,size=max(1,N//20),replace=False);eps[I]+=(N**0.4)*rng.normal(size=len(I));rare+=1
        else:eps=rng.normal(size=N)*rng.uniform(.01,2)
        new=ang+eps/N;good=abs(eps)<=1;bad=~good;e=np.sqrt(np.mean(eps**2))
        j=labels(ang,N);k=labels(new,N)
        oldF=kernel(ang[:,None]-ang[None,:],ms,ww)
        newF=kernel(new[:,None]-new[None,:],ms,ww)
        # Exact-support bin geometry and positive absolute envelope.
        assert np.all(abs(oldF)<=3000*N*kernel_env(j,j,N)+1e-10)
        assert np.all(abs(newF)<=3000*N*kernel_env(k,k,N)+1e-10)
        gg=good[:,None]&good[None,:];bb=bad[:,None]&bad[None,:]
        d=np.minimum(abs(j[:,None]-j[None,:]),N-abs(j[:,None]-j[None,:]))
        h=1/(1+np.maximum(2*np.pi*(d-1)-2,0)**2)
        assert np.sum(abs((newF-oldF)[gg]))/N**2<=5000*np.sum((abs(eps[:,None])+abs(eps[None,:]))[gg]*h[gg])/N+1e-10
        bo=np.bincount(j[bad],minlength=N);bn=np.bincount(k[bad],minlength=N)
        go=np.bincount(j[good],minlength=N);gn=np.bincount(k[good],minlength=N)
        # Explicit convolution envelope row sums with fixed periodic bins.
        K=kernel_env(np.arange(N),np.arange(N),N); K1=K[0].sum()
        bg=bad[:,None]&good[None,:]
        assert np.sum(abs(oldF[bb])+abs(newF[bb]))/N**2<=3000*K1*(bo@bo+bn@bn)/N+1e-10
        assert np.sum(abs(oldF[bg])+abs(newF[bg]))/N**2<=3000*K1*(np.linalg.norm(bo)*np.linalg.norm(go)+np.linalg.norm(bn)*np.linalg.norm(gn))/N+1e-10
        # Exact source-target bad transport counts with actual real
        # angular shifts; test per-target inequality and global Cauchy bound.
        Ssum=0;Esum=0
        for dest in np.flatnonzero(bn):
            I=np.where(bad & (k==dest))[0]
            x=np.bincount(j[I],minlength=N)
            S=int(np.sum(x.astype(object)**3));E=float(np.sum(eps[I]**2))
            B=len(I)
            assert E>=B and B**4<=256*S*E+1e-8
            Ssum+=S;Esum+=E;angular+=1
        assert Ssum<=int(np.sum(np.bincount(j,minlength=N).astype(object)**3))
        assert float(bn@bn)**2<=256*Ssum*Esum+1e-6
        pair+=1
# Explicit small exact-form sharpness family; background uniform
# (N−M)-clock has vanishing trace on every listed canonical clock, verified
# both by integer nondivisibility and by direct numerical Fourier sum.
sharp_finite=0; simple=0
for N in (101,401,1601,6401):
    q=max(2,int(N**F(1,5))); r=int(np.sqrt(N))//q; M=q*r; B=N-M
    back=2*np.pi*np.arange(B)/B
    cluster=np.repeat(2*np.pi*np.arange(q)/N+np.pi/N,r)
    src=np.r_[back,cluster]; dst=np.r_[back,np.full(M,np.pi/N)]
    ms=np.arange(5*N//4+1,7*N//4+1);ww=np.array([weight(m,N) for m in ms])
    assert np.all(ms%B!=0)
    # Exact analytic geometric sum of the cluster, no large dense matrices.
    p1=r*np.exp(1j*np.pi*ms/N)*(1-np.exp(2j*np.pi*ms*q/N))/(1-np.exp(2j*np.pi*ms/N))
    v1=np.sum(ww*abs(p1)**2)/N**2;v2=M*M*np.sum(ww)/N**2
    assert v1<=4*r*r*np.sum(ww)/N**2+1e-10
    e2=np.mean((N*(dst-src))**2)
    assert e2<=4*np.pi**2*r*q**3/N
    if N<=401:
        pbg=np.exp(1j*ms[:,None]*back).sum(axis=1)
        assert np.max(abs(pbg))<1e-8
        direct1=np.sum(ww*abs(np.exp(1j*ms[:,None]*src).sum(axis=1))**2)/N**2
        direct2=np.sum(ww*abs(np.exp(1j*ms[:,None]*dst).sum(axis=1))**2)/N**2
        assert abs(v1-direct1)<1e-9 and abs(v2-direct2)<1e-9
        # Tiny distinct perturbation check: no exact multiplicity needed.
        psrc=src+np.arange(N)/N**4
        pdst=dst+np.arange(N)/N**4
        assert len(set(psrc))==len(set(pdst))==N
        s1=np.sum(ww*abs(np.exp(1j*ms[:,None]*psrc).sum(axis=1))**2)/N**2
        s2=np.sum(ww*abs(np.exp(1j*ms[:,None]*pdst).sum(axis=1))**2)/N**2
        assert max(abs(s1-v1),abs(s2-v2))<=100/N
        simple+=1
    sharp_finite+=1
print('exact near/far split / target cubic-energy inequality / source cube global checks:',checks,targetchecks,cubes)
print('direct angular pair kernel fixtures / arrived bad target bins / rare-shift fixtures:',pair,angular,rare)
print('exact sharpness exponents / concrete canonical compression cases / simple perturbation:',sharp_arith,sharp_finite,simple)
print('PASS: general cubic RMS transfer and sharpness finite constituents; no fixed literal tau conclusion.')
