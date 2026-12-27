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

# Exact integer occupancies/transport in unfolded units; Fourier kernel
# normalization in radians checked separately.
checks=0;interp=0;young=0
for N in (17,41,97,205,512):
    for k in range(25):
        src=rng.integers(0,N,size=N)
        s=[int(x) for x in np.bincount(src,minlength=N)]
        # varying rare long shifts, including wrap multiple times
        dist=np.zeros(N,dtype=np.int64)
        I=rng.choice(N,size=min(N,max(1,k+1)),replace=False)
        dist[I]=rng.integers(-2*N,2*N+1,size=len(I))
        energy=sum(int(v)**2 for v in dist)
        groups={}
        for i,v in enumerate(dist):
            if abs(v)>1:groups.setdefault(dyadic(abs(v)),[]).append(i)
        target=(src+dist)%N
        for q,Iq in groups.items():
            b=[int(x) for x in np.bincount(target[Iq],minlength=N)]
            M=sum(b);B2=sum(v*v for v in b);B5=sum(v**5 for v in b)
            assert M*q*q<=energy
            assert B2**4<=M**3*B5
            interp+=1
            W=[l for l in range(N) if min(l,N-l)<=2*q]
            c=[sum(s[(j-l)%N] for l in W) for j in range(N)]
            assert all(x<=y for x,y in zip(b,c))
            assert sum(x**5 for x in c)<=len(W)**5*sum(x**5 for x in s)
            assert len(W)<=5*q
            young+=1
            # Exact cleared p=5 interpolation/dyadic power budget:
            # ||b||_2^8 * q <= 5^5 (sum s^5) (total transport energy)^3.
            assert B2**4*q<=5**5*sum(x**5 for x in s)*energy**3
            checks+=1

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
        # Independently group all arrived bad points by their true displacements.
        groups={}
        for idx in np.where(bad)[0]:
            q=2**int(np.floor(np.log2(abs(eps[idx]))));groups.setdefault(q,[]).append(idx)
        s=np.bincount(j,minlength=N);s5=float(np.sum(s.astype(float)**5))
        lhs=0.
        for q,I in groups.items():
            b=np.bincount(k[I],minlength=N)
            assert len(I)*q*q<=N*e*e+1e-8
            # Bin length 2π/N; source/target bin labels difference ≤q/π+1.
            W=np.array([l for l in range(N) if min(l,N-l)<=int(np.ceil(q/np.pi))+1])
            bound=sum((np.roll(s,l) for l in W),np.zeros(N,dtype=int))
            assert np.all(b<=bound)
            assert (b@b)**4<=len(I)**3*float(np.sum(b.astype(float)**5))+1e-6
            lhs+=np.linalg.norm(b)
            angular+=1
        assert np.linalg.norm(bn)<=lhs+1e-8
        pair+=1
print('exact dyadic occupancy / p5 interpolation / finite Young checks:',checks,interp,young)
print('direct angular pair kernel fixtures / dyadic angular groups / rare-shift fixtures:',pair,angular,rare)
print('PASS: general finite RMS transfer constituents only, no fixed literal tau conclusion.')
