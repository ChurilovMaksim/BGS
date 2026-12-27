if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(20261230)


def transform_controls():
    coeff=swaps=0
    for n,m in [(3,4),(5,3),(9,2),(3,6),(5,4)]:
        shp=(n,)*m;M=n**m;Z=n*rng.random(shp)*np.exp(2j*np.pi*rng.random(shp));F=abs(Z)**2
        a=float(rng.random()*n*n);idx=(0,)*m;zz=Z.copy();zz[idx]=np.sqrt(a)*np.exp(.71j);FF=abs(zz)**2
        raw=np.fft.ifftn(F);out=np.fft.ifftn(FF);delta=(a-F[idx])/M
        assert np.max(abs(out-raw-delta))<1e-12
        assert abs(np.linalg.norm((out-raw).ravel())-abs(delta)*np.sqrt(M))<1e-12
        assert abs(np.fft.fftn(out)[idx]-a)<1e-10
        for w in product(range(n),repeat=m):assert abs(out[tuple((-v)%n for v in w)]-out[w].conjugate())<1e-12;coeff+=1
        b=tuple(int(x) for x in rng.integers(0,n,size=m));b=(1,)+b[1:];zs=Z.copy();zs[idx],zs[b]=Z[b],Z[idx];sF=abs(zs)**2;sraw=np.fft.ifftn(sF);d=(F[b]-F[idx])/M
        for w in product(range(n),repeat=m):
            target=d*(1-np.exp(2j*np.pi*sum(a*v for a,v in zip(b,w))/n));assert abs(sraw[w]-raw[w]-target)<1e-12;swaps+=1
        assert np.array_equal(np.sort_complex(zs.ravel()),np.sort_complex(Z.ravel()))
    return coeff,swaps


def excluded_and_activity():
    checks=0
    for n,k,d,gaps in [(3,2,2,[1,1]),(3,3,1,[1,1,1]),(5,2,2,[1,0]),(9,2,1,[0,1])]:
        starts=[];t=0
        for g in gaps:starts.append(t);t+=d+g
        m=t;bad=0;counts=[0]*(d+1);picked=[0]*(d+1)
        for w in product(range(n),repeat=m):
            blocks=[w[s:s+d] for s in starts];orient=[min(x,tuple((-a)%n for a in x)) for x in blocks];ex=any(all(a==0 for a in x) for x in blocks) or len(set(orient))<k
            bad+=ex;h=sum(a!=0 for a in blocks[0]);counts[h]+=1
            if not ex and sum(w)%3==1:picked[h]+=1
        assert bad<=k*k*n**(m-d)
        assert counts==[n**(m-d)*__import__('math').comb(d,h)*(n-1)**h for h in range(d+1)]
        for z in (.1+.3j,-.4+.2j,1j):
            lhs=abs(sum(a*z**h for h,a in enumerate(picked)));rhs=n**(m-d)*(1+(n-1)*abs(z))**d;assert lhs<=rhs+1e-9;checks+=1
    return checks


print('independent composite/prime carrier point overwrite and exact distribution swap Fourier controls:',transform_controls())
print('exact disjoint free-seam exclusion count and complex activity bounds:',excluded_and_activity())
